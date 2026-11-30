# Apresentação final

[Índice](../README.md) · [← Sprint 5](sprint-5.md)

No máximo cinco minutos, com o projeto do princípio ao fim e o Sprint 5. Os diapositivos são em LaTeX (Beamer), na primeira pessoa do plural. O cartão é o [EDS-197](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-197).

## Onde estão os ficheiros

```
docs/entregaveis/sprint-5/apresentacao/
  apresentacao_final.tex   os 9 diapositivos
  imagens/                 capturas da aplicação (ecra-*) e o diagrama da arquitetura
```

A pasta pode ir inteira para o Overleaf.

## Como compilar

1. Fazer um zip da pasta `docs/entregaveis/sprint-5/apresentacao/`.
2. No Overleaf: **New Project → Upload Project** e escolher o zip.
3. **Compiler: pdfLaTeX** e **Main document: apresentacao_final.tex**.
4. **Recompile**. O PDF fica em 16:9.

## Os 5 minutos

Falam o Product Owner (Rui) e o Scrum Master (Tiago). Os outros três respondem sobre o módulo que fizeram.

| # | Diapositivo | Quem | Tempo | A ideia a passar |
|---|---|---|---|---|
| 1 | Título | Rui | 10 s | O nome do sistema e a equipa |
| 2 | O problema e o que fizemos | Rui | 30 s | Pedidos espalhados; o sistema junta tudo |
| 3 | Como trabalhámos | Rui | 35 s | Cinco sprints, papéis rodados, Jira, Character.ai |
| 4 | Dos requisitos ao protótipo | Rui | 25 s | Personas, wireframes, mockups e modelação |
| 5 | Arquitetura | Tiago | 40 s | Monólito modular; IA com Gemma 4 local |
| 6 | O sistema | Tiago | 45 s | Quatro ecrãs: priorização, quadro, roadmap, dashboard |
| 7 | O Sprint 5 | Rui | 35 s | Objetivo, ecrãs, quem fez o quê |
| 8 | Qualidade e versões | Tiago | 30 s | Testes, cobertura, uma versão por sprint |
| 9 | O que aprendemos e perguntas | Tiago | 30 s | O que correu mal e bem |

Somam 4 minutos e 40 segundos: o limite é 5 minutos e sobram 20 segundos para as trocas. A demonstração ao vivo não entra: as capturas do diapositivo 6 fazem esse papel. Se o professor pedir para ver, ter a aplicação aberta (`docker compose up --build`) com a conta `ricardo`.

## O que está a laranja (`\atualizar`)

O que ainda depende dos pushes, dos pontos feitos ou da `v1.0.0` fica em `\atualizar{...}` e sai a laranja. Antes de apresentar:

1. Confirmar cada frase a laranja; corrigir se não bater com o que aconteceu.
2. Pôr os números finais (pontos feitos e versão) e confirmar os testes e a cobertura com os comandos em [Testes](../06-codigo/testes.md).
3. Se o ecrã mudou, trocar as capturas em `imagens/`.
4. No fim, na linha `\newcommand{\atualizar}...`, trocar `laranja` por `tinta`.

## Perguntas que podem fazer

- **Porque um monólito e não microserviços?** Somos cinco, um só deploy; as fronteiras entre módulos chegam. Ver [D1](../04-arquitetura/decisoes.md).
- **E se a IA falhar?** O modelo local (Gemma 4) ou a regra local fazem a sugestão; o ecrã diz de onde veio. Ver [IA no sistema](../04-arquitetura/ia.md).
- **Como sabem que o código funciona?** Os testes correm em cada push; o CI falha abaixo de 90 % de cobertura.
- **Quem fez o quê?** Jira (responsável) e GitHub (autor do commit).
- **Onde estão os registos das cerimónias?** Epic EDS-3; a equipa preenche o que ainda estiver vazio.

## Ver também

- [Sprint 5](sprint-5.md), com a verificação do enunciado ponto por ponto
- [Apresentação do Sprint 4](apresentacao-sprint-4.md)
