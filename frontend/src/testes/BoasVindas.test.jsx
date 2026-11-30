/* Front-end: BoasVindas.test.jsx. */
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import App from "../App.jsx";
import Entrar from "../paginas/Entrar.jsx";
import { simularApi } from "./simular.js";

afterEach(cleanup);

describe("boas-vindas (ecrã 00)", () => {
  it("quem ainda não entrou vê para que serve o sistema e as duas saídas", async () => {
    simularApi({ "/contas/eu/": { autenticado: false } });
    render(<MemoryRouter initialEntries={["/"]}><App /></MemoryRouter>);
    expect(await screen.findByRole("heading", { level: 1, name: "Os pedidos de todos, num só quadro." })).toBeTruthy();
    expect(screen.getAllByRole("listitem")).toHaveLength(4);
    expect(screen.getByRole("link", { name: "Criar conta" }).getAttribute("href")).toBe("/entrar?modo=registar");
    expect(screen.getAllByRole("link", { name: "Entrar" }).every((l) => l.getAttribute("href") === "/entrar")).toBe(true);
    expect(screen.queryByRole("navigation")).toBeNull();
  });

  it("quem já entrou vai direto para o sistema", async () => {
    simularApi({
      "/contas/eu/": { autenticado: true, utilizador: { username: "ricardo", papel: "product_owner" } },
      "/colaboracao/notificacoes/": { por_ler: 0, itens: [] },
      "/categorias/": [], "/etiquetas/": [], "/pedidos/": { results: [] },
    });
    render(<MemoryRouter initialEntries={["/"]}><App /></MemoryRouter>);
    expect(await screen.findByRole("navigation")).toBeTruthy();
    expect(screen.queryByText("Os pedidos de todos, num só quadro.")).toBeNull();
  });

  it("um endereço que não existe mostra uma mensagem e um caminho de volta", async () => {
    simularApi({
      "/contas/eu/": { autenticado: true, utilizador: { username: "ricardo", papel: "product_owner" } },
      "/colaboracao/notificacoes/": { por_ler: 0, itens: [] },
    });
    render(<MemoryRouter initialEntries={["/nada"]}><App /></MemoryRouter>);
    expect(await screen.findByRole("heading", { name: "Página não encontrada" })).toBeTruthy();
    expect(screen.getByRole("link", { name: "Ir para os pedidos" }).getAttribute("href")).toBe("/pedidos");
  });

  it("Criar conta abre o ecrã 01 já no registo", () => {
    render(<MemoryRouter initialEntries={["/entrar?modo=registar"]}><Entrar aoEntrar={() => {}} /></MemoryRouter>);
    expect(screen.getByRole("heading", { name: "Criar conta" })).toBeTruthy();
    expect(screen.getByLabelText("Email")).toBeTruthy();
  });
});
