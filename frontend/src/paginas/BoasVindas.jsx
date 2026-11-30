/* Ecrã: BoasVindas. */
import { Link } from "react-router-dom";

const PASSOS = [
  ["Pedir e votar", "Ao escrever, aparecem os pedidos parecidos para votar em vez de repetir.", "novo", "Novo"],
  ["Analisar e priorizar", "Impacto, esforço e votos. A IA sugere a ordem; o Product Owner decide.", "em_analise", "Em análise"],
  ["Planear e fazer", "Backlog, sprint e quadro, sem passar a capacidade da equipa.", "em_desenvolvimento", "Em desenvolvimento"],
  ["Acompanhar", "Roadmap, releases e métricas, sempre com os dados do sistema.", "concluido", "Concluído"],
];

// Ecrã 00. Quem ainda não entrou vê para que serve o sistema e escolhe Entrar ou Criar conta (Figma, Alta Fidelidade).
export default function BoasVindas() {
  return (
    <div className="ecra-boas-vindas">
      <header className="boas-vindas-topo">
        <span className="marca"><span className="marca-postit" aria-hidden="true" />Roadmap</span>
        <Link to="/entrar" className="botao secundario">Entrar</Link>
      </header>
      <main className="boas-vindas-corpo">
        <section className="apresentacao">
          <p className="sobretitulo">Pedidos de funcionalidades e roadmap</p>
          <h1>Os pedidos de todos, num só quadro.</h1>
          <p className="lead">Os clientes pedem e votam. A equipa de produto analisa, prioriza com ajuda da IA e planeia sprints e releases. Todos veem onde está cada pedido.</p>
          <div className="botoes">
            <Link to="/entrar" className="botao">Entrar</Link>
            <Link to="/entrar?modo=registar" className="botao secundario">Criar conta</Link>
          </div>
          <p className="nota">Quem se regista começa como cliente. O administrador dá a cada um o papel na equipa.</p>
        </section>
        <section className="ficha-passos" aria-labelledby="passos">
          <span className="fita-cola" aria-hidden="true" />
          <h2 id="passos" className="titulo-mao">Do pedido à entrega</h2>
          <ol>
            {PASSOS.map(([titulo, detalhe, estado, nome]) => (
              <li key={titulo}>
                <div>
                  <strong>{titulo}</strong>
                  <p>{detalhe}</p>
                </div>
                <span className={`estado estado-${estado}`}>{nome}</span>
              </li>
            ))}
          </ol>
          <div className="postit"><p>A IA só sugere. Quem decide é sempre o Product Owner.</p></div>
        </section>
      </main>
      <footer className="nota">Para clientes, product managers, Product Owners, programadores e gestores de projeto.</footer>
    </div>
  );
}
