/* Front-end: CargaEquipas.test.jsx. */
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import CargaEquipas from "../paginas/CargaEquipas.jsx";
import { simularApi } from "./simular.js";

afterEach(cleanup);

const CARGA = {
  sprint: "Sprint 4",
  equipas: [
    { id: 1, nome: "Equipa A", capacidade: 10, total: 12, acima: true, pessoas: ["diogo"], tipos: { novo: 8, manutencao: 0, bugs: 4, administrativo: 0 } },
    { id: 2, nome: "Equipa B", capacidade: 10, total: 0, acima: false, pessoas: [], tipos: { novo: 0, manutencao: 0, bugs: 0, administrativo: 0 } },
  ],
  itens: [{ pedido: 5, titulo: "Exportar", equipa: 1, tipo: "novo", compromisso: false, esforco: 8 }],
};

function abrir(papel, respostas = {}) {
  const fetchFalso = simularApi({ "/metricas/carga/": CARGA, ...respostas });
  render(<MemoryRouter><CargaEquipas utilizador={{ papel }} /></MemoryRouter>);
  return fetchFalso;
}

describe("carga das equipas", () => {
  it("separa por tipo de trabalho e avisa acima da capacidade (Helena)", async () => {
    abrir("cliente");
    expect(await screen.findByText("Acima da capacidade")).toBeTruthy();
    for (const tipo of ["Novo", "Manutenção", "Bugs", "Administrativo"]) {
      expect(screen.getByRole("columnheader", { name: tipo })).toBeTruthy();
    }
    expect(screen.getByRole("img", { name: "Equipa A: 12 de 10 pontos" })).toBeTruthy();
    expect(screen.getByLabelText("Tipo de Exportar").disabled).toBe(true);
    expect(screen.queryByLabelText("Capacidade da Equipa A")).toBeNull();
  });

  it("a Helena muda o tipo e a equipa", async () => {
    const fetchFalso = abrir("gestor_projeto", { "/backlog/5/trabalho/": {}, "/backlog/5/equipa/": {} });
    fireEvent.change(await screen.findByLabelText("Tipo de Exportar"), { target: { value: "bugs" } });
    fireEvent.change(screen.getByLabelText("Equipa de Exportar"), { target: { value: "2" } });
    const corpo = (parte) => JSON.parse(fetchFalso.mock.calls.find(([url]) => url.includes(parte))[1].body);
    expect(corpo("/backlog/5/trabalho/")).toEqual({ tipo: "bugs" });
    expect(corpo("/backlog/5/equipa/")).toEqual({ equipa: 2 });
  });

  it("o Product Owner atribui equipas mas não muda o tipo", async () => {
    abrir("product_owner");
    expect((await screen.findByLabelText("Equipa de Exportar")).disabled).toBe(false);
    expect(screen.getByLabelText("Tipo de Exportar").disabled).toBe(true);
  });

  it("se o servidor recusar a capacidade, o erro aparece", async () => {
    abrir("gestor_projeto");
    const campo = await screen.findByLabelText("Capacidade da Equipa A");
    fireEvent.submit(campo.form);
    expect(await screen.findByRole("alert")).toBeTruthy();
  });

  it("sem sprint diz isso", async () => {
    abrir("gestor_projeto", { "/metricas/carga/": { sprint: null, equipas: [], itens: [] } });
    expect(await screen.findByText(/Não há nenhum sprint/)).toBeTruthy();
  });
});
