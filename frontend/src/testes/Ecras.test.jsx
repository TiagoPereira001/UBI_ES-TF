import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";

afterEach(cleanup);

const abrir = (Ecra) => render(<MemoryRouter><Ecra /></MemoryRouter>);

describe("ecrãs com dados de exemplo", () => {
  const ECRAS = [
  ];

  it.each(ECRAS)("%#: abre e avisa que os dados são de exemplo", (Ecra, titulo) => {
    abrir(Ecra);
    expect(screen.getByRole("heading", { name: titulo })).toBeTruthy();
    expect(screen.getByText(/dados de exemplo/)).toBeTruthy();
  });
});
