# Agent Instructions

## Papel

Atuar como agente sugestor, arquiteto e executor cuidadoso para o exercicio TE-251.

## Regras Do Projeto

- Documentar toda decisao relevante no vault antes ou durante a execucao.
- Manter `raw/` como camada imutavel de fontes brutas.
- Usar `vault/log.md` como historico append-only.
- Registrar arquitetura em `vault/arquitetura.md`.
- Registrar decisoes em `vault/design-decisions.md`.
- Registrar ferramentas, skills e modelos em `vault/ferramentas-modelos-skills.md`.
- Nao registrar secrets, tokens ou dados pessoais de terceiros.
- Preferir nomes de arquivos ASCII.
- Toda evidencia de benchmark deve ter modelo, prompt, timestamp aproximado, latencia e criterio de score.

## Harness Engineering

Aplicar o principio: Agent = Model + Harness. O harness deste projeto e composto por filesystem, Git, vault Obsidian, memoria JSONL, prompts versionados, checklist de benchmark, logs e verificacao.
