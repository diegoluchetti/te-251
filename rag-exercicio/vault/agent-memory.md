# Agent Memory

## Perfil Do Projeto

- Projeto academico TE-251, segunda entrega.
- Tema: Open WebUI, RAG local e benchmark de modelos <=1B.
- Dominio desejado: setor aeronautico.
- Estilo de comunicacao atual: caveman mode, conciso.

## Decisoes Atuais

- Vault Obsidian em `vault/`.
- Memoria dos modelos em `memory/*.jsonl`.
- Memoria do agente em Markdown, nao JSONL.
- Modelos iniciais: Qwen2.5 0.5B Instruct, Gemma 3 1B IT, Llama 3.2 1B Instruct.
- Corpus RAG definido como documento unico de 403 paginas: `raw/corpus/14_cfr_part_25_2026-04-30.pdf`.
- Arquitetura RAG escolhida: Open WebUI + harness leve.
- Docker verificado: 29.2.0.
- Ollama verificado: 0.21.0.
- `qwen2.5:0.5b`, `gemma3:1b` e `llama3.2:1b` estao baixados localmente.
- Open WebUI esta rodando em Docker no container `open-webui`, acessivel em `http://localhost:3000`.
- Container Open WebUI consegue acessar Ollama via `host.docker.internal:11434`.
- Knowledge `TE-251` criada no Open WebUI com `14_cfr_part_25_2026-04-30.pdf` importado.

## Proximas Acoes

- Verificar Git/layout.
- Registrar parametros visiveis de chunking/retrieval da Knowledge, se disponiveis.
- Executar Benchmark A/B e preencher CSV/JSONL/relatorio.
- Executar benchmark e preencher relatorio.
