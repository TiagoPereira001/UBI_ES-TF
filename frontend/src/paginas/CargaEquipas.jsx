/* Ecrã: CargaEquipas. */
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api.js";
import Cabecalho from "../componentes/Cabecalho.jsx";
import { iniciais } from "../componentes/formatos.js";

const TIPOS = [["novo", "Novo"], ["manutencao", "Manutenção"], ["bugs", "Bugs"], ["administrativo", "Administrativo"]];

// Ecrã 15. Carga em pontos e por tipo de trabalho; passar a capacidade gera aviso (Helena, US-28).
export default function CargaEquipas({ utilizador }) {
  const [dados, setDados] = useState(null);
  const [erro, setErro] = useState("");
  const gere = utilizador?.papel === "gestor_projeto";
  const atribui = gere || utilizador?.papel === "product_owner";

  const carregar = () => api.carga().then(setDados);

  useEffect(() => {
    carregar().catch(() => setErro("Não foi possível carregar a carga das equipas."));
  }, []);

  async function fazer(acao) {
    setErro("");
    try {
      await acao();
      await carregar();
    } catch (falha) {
      setErro(falha.dados?.erro || "Não foi possível guardar.");
    }
  }

  function guardarCapacidade(evento, equipa) {
    evento.preventDefault();
    fazer(() => api.mudarCapacidade(equipa.id, Number(new FormData(evento.target).get("capacidade"))));
  }

  if (!dados) return erro ? <p role="alert">{erro}</p> : <p>A carregar...</p>;
  const { sprint, equipas, itens } = dados;
  const escala = Math.max(1, ...equipas.map((e) => Math.max(e.total, e.capacidade))) * 1.05;
  const semEquipa = itens.filter((i) => !i.equipa).length;

  return (
    <section>
      <Cabecalho titulo="Carga das equipas" sub={sprint ? `${sprint} · pontos por acabar` : "Não há nenhum sprint em curso nem planeado."} />
      {erro && <p role="alert">{erro}</p>}
      <div className="painel carga">
        {equipas.map((e) => (
          <div key={e.id} className="linha-carga">
            <Link to="/equipa"><strong>{e.nome}</strong></Link>
            <span className="avatares">{e.pessoas.map((p) => <span key={p} className="avatar" title={p}>{iniciais(p)}</span>)}</span>
            <div className="pista-carga" role="img" aria-label={`${e.nome}: ${e.total} de ${e.capacidade} pontos`}>
              {TIPOS.map(([chave]) => <span key={chave} className={`tipo ${chave}`} style={{ width: `${(e.tipos[chave] / escala) * 100}%` }} />)}
              <span className="capacidade" style={{ left: `${(e.capacidade / escala) * 100}%` }} />
            </div>
            <span className={e.acima ? "alerta" : undefined}>
              {e.total} / {e.capacidade}{e.acima && <> · <span>Acima da capacidade</span></>}
            </span>
          </div>
        ))}
        <ul className="legenda">
          {TIPOS.map(([chave, nome]) => <li key={chave}><span className={`tipo ${chave}`} />{nome}</li>)}
          <li><span className="capacidade-legenda" />capacidade</li>
        </ul>
      </div>
      <div className="painel tabela-painel">
        <table>
          <thead>
            <tr><th>Equipa</th>{TIPOS.map(([, nome]) => <th key={nome}>{nome}</th>)}<th>Total</th>{gere && <th>Capacidade</th>}</tr>
          </thead>
          <tbody>
            {equipas.map((e) => (
              <tr key={e.id}>
                <td>{e.nome}</td>{TIPOS.map(([chave]) => <td key={chave}>{e.tipos[chave]}</td>)}<td>{e.total} / {e.capacidade}</td>
                {gere && (
                  <td>
                    <form onSubmit={(evento) => guardarCapacidade(evento, e)}>
                      <input name="capacidade" type="number" min="0" max="999" required defaultValue={e.capacidade} aria-label={`Capacidade da ${e.nome}`} />
                      <button className="secundario pequeno">Guardar</button>
                    </form>
                  </td>
                )}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {itens.length > 0 && (
        <div className="painel tabela-painel">
          <table>
            <thead><tr><th>Trabalho do sprint</th><th>Pontos</th><th>Equipa</th><th>Tipo</th></tr></thead>
            <tbody>
              {itens.map((i) => (
                <tr key={i.pedido}>
                  <td><Link to={`/pedidos/${i.pedido}`}>{i.titulo}</Link></td>
                  <td>{i.esforco}</td>
                  <td>
                    <select className="pequeno" aria-label={`Equipa de ${i.titulo}`} disabled={!atribui} value={i.equipa ?? ""} onChange={(e) => fazer(() => api.atribuirEquipa(i.pedido, e.target.value ? Number(e.target.value) : null))}>
                      <option value="">Sem equipa</option>
                      {equipas.map((e) => <option key={e.id} value={e.id}>{e.nome}</option>)}
                    </select>
                  </td>
                  <td>
                    <select className="pequeno" aria-label={`Tipo de ${i.titulo}`} disabled={!gere} value={i.tipo} onChange={(e) => fazer(() => api.classificarTrabalho(i.pedido, { tipo: e.target.value }))}>
                      {TIPOS.map(([chave, nome]) => <option key={chave} value={chave}>{nome}</option>)}
                    </select>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {semEquipa > 0 && <p className="nota">{semEquipa} {semEquipa === 1 ? "item ainda não tem equipa e não conta" : "itens ainda não têm equipa e não contam"} na carga.</p>}
    </section>
  );
}
