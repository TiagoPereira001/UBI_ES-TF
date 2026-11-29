import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import CargaEquipas from "../paginas/CargaEquipas.jsx";

afterEach(cleanup);

const abrir = (Ecra) => render(<MemoryRouter><Ecra /></MemoryRouter>);

describe("ecrãs com dados de exemplo", () => {
  const ECRAS = [
    [CargaEquipas, "Carga das equipas"],
  ];

  it.each(ECRAS)("%#: abre e avisa que os dados são de exemplo", (Ecra, titulo) => {
    abrir(Ecra);
    expect(screen.getByRole("heading", { name: titulo })).toBeTruthy();
    expect(screen.getByText(/dados de exemplo/)).toBeTruthy();
  });
});

describe("o que as personas pediram", () => {
  it("carga: separa por tipo de trabalho e avisa acima da capacidade (Helena)", () => {
    abrir(CargaEquipas);
    for (const tipo of ["Novo", "Manutenção", "Bugs", "Administrativo"]) {
      expect(screen.getByRole("columnheader", { name: tipo })).toBeTruthy();
    }
    expect(screen.getByText("Acima da capacidade")).toBeTruthy();
  });
});
