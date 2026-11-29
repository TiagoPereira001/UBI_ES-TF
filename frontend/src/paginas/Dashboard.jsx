import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api.js";
import Cabecalho from "../componentes/Cabecalho.jsx";

const PERIODOS = [[30, "últimos 30 dias"], [90, "últimos 3 meses"], [365, "último ano"]];
const MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"];
const ESTADOS_RELEASE = { planeada: "planeada", em_curso: "em curso", lancada: "lançada" };

const dias = (valor) => (valor === null ? "—" : `${String(valor).replace(".", ",")} dias`);

// Ecrã 14. Números calculados a partir do histórico de estados, sem relatórios à mão (Helena). Sem horas nem commits.
export default function Dashboard() {
  const [periodo, setPeriodo] = useState(90);
  const [dados, setDados] = useState(null);
  const [erro, setErro] = useState("");

  useEffect(() => {
    api.metricas(periodo).then(setDados).catch(() => setErro("Não foi possível carregar as métricas."));
  }, [periodo]);

  if (!dados) return erro ? <p role="alert">{erro}</p> : <p>A carregar...</p>;

  const taxa = dados.submetidos ? Math.round((100 * dados.aprovados) / dados.submetidos) : 0;
  const numeros = [
    ["Submetidos", dados.submetidos, "pedidos novos"],
    ["Aprovados", dados.aprovados, `${taxa}% dos submetidos`],
    ["Rejeitados", dados.rejeitados, "com razão escrita"],
    ["Lead time", dias(dados.lead_time_dias), "do pedido à entrega"],
    ["Cycle time", dias(dados.cycle_time_dias), "do início à entrega"],
  ];
  const maiorRelease = Math.max(1, ...dados.por_release.map((r) => r.total));
  const maiorMes = Math.max(1, ...dados.por_mes.map((m) => m.submetidos));
  const rotulo = (lista, campo, nome) => lista.map((x) => `${nome(x)}: ${x[campo]}`).join(", ");

  return (
    <section>
      <Cabecalho titulo="Dashboard" sub={PERIODOS.find(([d]) => d === periodo)[1]}>
        <select className="filtro" aria-label="Período" value={periodo} onChange={(e) => setPeriodo(Number(e.target.value))}>
          {PERIODOS.map(([d, nome]) => <option key={d} value={d}>{nome}</option>)}
        </select>
      </Cabecalho>
      <dl className="painel numeros">
        {numeros.map(([nome, valor, nota]) => (
          <div key={nome}><dt>{nome}</dt><dd>{valor}</dd><dd className="suave">{nota}</dd></div>
        ))}
      </dl>
      <div className="grelha-lado">
        <div className="painel">
          <h2 className="titulo-mao">Funcionalidades por release</h2>
          {dados.por_release.length ? (
            <div className="barras" role="img" aria-label={rotulo(dados.por_release, "total", (r) => r.nome)}>
              {dados.por_release.map((r) => (
                <div key={r.id} className="barra-vertical">
                  <strong>{r.total}</strong>
                  <span className={`coluna-barra ${r.estado}`} style={{ height: `${(r.total / maiorRelease) * 100}%` }} />
                  <span className="suave">{r.nome} · {ESTADOS_RELEASE[r.estado]}</span>
                </div>
              ))}
            </div>
          ) : (
            <p className="nota">Ainda não há releases no <Link to="/roadmap">roadmap</Link>.</p>
          )}
        </div>
        <div className="coluna">
          <div className="painel">
            <h2 className="titulo-mao">Pedidos submetidos por mês</h2>
            <div className="barras" role="img" aria-label={rotulo(dados.por_mes, "submetidos", (m) => MESES[m.mes - 1])}>
              {dados.por_mes.map((m) => (
                <div key={`${m.ano}-${m.mes}`} className="barra-vertical">
                  <strong>{m.submetidos}</strong>
                  <span className="coluna-barra planeada" style={{ height: `${(m.submetidos / maiorMes) * 100}%` }} />
                  <span className="suave">{MESES[m.mes - 1]}</span>
                </div>
              ))}
            </div>
          </div>
          <div className="painel">
            <h2 className="titulo-mao">Paradas há mais de três dias</h2>
            {dados.paradas.length ? (
              <ul className="linhas">
                {dados.paradas.map((p) => (
                  <li key={p.id}><Link to={`/pedidos/${p.id}`}>{p.titulo}</Link><span className="suave">{p.estado_nome} há {p.dias} dias</span></li>
                ))}
              </ul>
            ) : (
              <p className="nota">Nenhum pedido está parado.</p>
            )}
          </div>
        </div>
      </div>
      <p className="nota">Lead time conta desde o dia do pedido; cycle time desde que a funcionalidade entra Em desenvolvimento. As duas acabam em Concluído. <Link to="/dashboard/carga">Ver a carga das equipas</Link>.</p>
    </section>
  );
}
