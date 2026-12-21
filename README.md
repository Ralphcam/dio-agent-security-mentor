# DIO Agent — Mentor de Cibersegurança (`vulnerability-analysis`)

Evolução documental do **DIO Agent** (`digitalinnovationone/dio-agent`) para atuar como mentor de AppSec e defesa, estruturando análise de risco (**impacto, probabilidade e severidade**), perguntas de contexto e correções guiadas apenas por arquivos Markdown e exemplos isolados.

## Status de Execução
Por restrições de ambiente no momento da submissão, este repositório foi montado via interface web do GitHub **sem execução local do Hermes nem captura de tela forjada**. Todos os caminhos citados existem neste repositório.

## Especialização e Melhoria Escolhida
- **Especialização:** Mentor de segurança focado em triagem contextual antes de recomendar comandos.
- **Melhoria escolhida:** Padronização da saída em **Impacto, Probabilidade e Severidade** + separação explícita entre código vulnerável (`examples/app_vulnerable.py`) e corrigido (`examples/app_fixed.py`).

## Arquivos Criados / Ajustados
- `skills/vulnerability-analysis/SKILL.md` — Roteiro da skill com `name`, `description` e regras defensivas.
- `skills/vulnerability-analysis/README.md` — Explicação humana da skill.
- `agent/knowledge/security-basics.md` — Conceitos base e tríade CID.
- `agent/persona.md` — Postura de mentoria e exigência de contexto.
- `AGENTS.md` — Registro da skill na tabela de roteamento.
- `examples/app_vulnerable.py` e `examples/app_fixed.py` — Cenário didático de SQL Injection e parametrização.

## Como Rodar no Harness (Referência)
1. Clone o repositório base ou este fork/repositório e abra o terminal **na raiz do projeto**.
2. Instale/configure o Hermes conforme a documentação oficial do projeto base.
3. Invoque o agente descrevendo o cenário (ex.: revisão de `examples/app_vulnerable.py` ou exposição de servidor de laboratório) e valide as perguntas de contexto antes da correção.
