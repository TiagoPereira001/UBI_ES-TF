/* Front-end: Dashboard.test.jsx. */
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import Dashboard from "../paginas/Dashboard.jsx";
import { simularApi } from "./simular.js";

afterEach(cleanup);

const PROGRESSO = [{
  id: 1, nome: "Release 1.0", estado: "em_curso", progresso: 33, em_risco: true, dias_de_atraso: 5,
  por_fazer: [{ id: 8, titulo: "Zona do cliente", estado_nome: "Aprovado", compromisso: true, no_backlog: true }],
}];

const METRICAS = {
  dias: 90, submetidos: 4, aprovados: 3, rejeitados: 1, lead_time_dias: 12.5, cycle_time_dias: null,
  por_mes: [{ ano: 2026, mes: 10, submetidos: 1 }, { ano: 2026, mes: 11, submetidos: 3 }],
  por_release: [{ id: 1, nome: "Release 1.0", estado: "em_curso", total: 2 }],
  paradas: [{ id: 7, titulo: "Ligação ao Slack", estado_nome: "Aprovado", dias: 5 }],
};

describe("dashboard", () => {
  it("mostra os números, por release e as paradas (Helena)", async () => {
    simularApi({ "/metricas/": METRICAS, "/metricas/progresso/": PROGRESSO });
    render(<MemoryRouter><Dashboard /></MemoryRouter>);
    expect(await screen.findByText("75% dos submetidos")).toBeTruthy();
    expect(screen.getByText("12,5 dias")).toBeTruthy();
    expect(screen.getByText("—")).toBeTruthy();
    expect(screen.getByRole("img", { name: "Release 1.0: 2" })).toBeTruthy();
    expect(screen.getByText("Aprovado há 5 dias")).toBeTruthy();
  });

  it("mudar o período pede os números de novo", async () => {
    const fetchFalso = simularApi({ "/metricas/": METRICAS, "/metricas/progresso/": PROGRESSO });
    render(<MemoryRouter><Dashboard /></MemoryRouter>);
    fireEvent.change(await screen.findByLabelText("Período"), { target: { value: "30" } });
    await screen.findByText("75% dos submetidos");
    expect(fetchFalso.mock.calls.some(([url]) => url.includes("dias=30"))).toBe(true);
  });

  it("mostra o atraso de cada release e deixa exportar", async () => {
    simularApi({ "/metricas/": METRICAS, "/metricas/progresso/": PROGRESSO });
    render(<MemoryRouter><Dashboard utilizador={{ papel: "cliente" }} /></MemoryRouter>);
    expect(await screen.findByText(/33% feito · atrasada 5 dias/)).toBeTruthy();
    expect(screen.getByRole("link", { name: "Exportar CSV" }).getAttribute("href")).toBe("/api/metricas/progresso.csv");
    expect(screen.queryByRole("checkbox")).toBeNull();
  });

  it("a Helena desmarca um compromisso", async () => {
    const fetchFalso = simularApi({ "/metricas/": METRICAS, "/metricas/progresso/": PROGRESSO, "/backlog/8/trabalho/": {} });
    render(<MemoryRouter><Dashboard utilizador={{ papel: "gestor_projeto" }} /></MemoryRouter>);
    fireEvent.click(await screen.findByRole("checkbox", { name: "Compromisso: Zona do cliente" }));
    await screen.findByText(/33% feito/);
    const envio = fetchFalso.mock.calls.find(([url]) => url.includes("/backlog/8/trabalho/"));
    expect(JSON.parse(envio[1].body)).toEqual({ compromisso: false });
  });
});
