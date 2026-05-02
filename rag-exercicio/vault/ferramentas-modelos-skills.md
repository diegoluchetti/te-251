# Ferramentas, Modelos E Skills

## Agente De Desenvolvimento

| Item | Descricao | Uso neste projeto |
|---|---|---|
| Cursor Agent | Ambiente agentico no Cursor IDE | Planejamento, scaffold, documentacao e apoio tecnico |
| Modelo do agente | GPT-5.5 | Execucao deste prompt e organizacao do projeto |
| Caveman skill | Comunicacao ultra-concisa | Respostas curtas ao usuario durante desenvolvimento |
| Superpowers: using-superpowers | Roteamento de skills | Disciplina de processo |
| Superpowers: brainstorming | Exploracao e desenho antes de implementar | Definicao do scaffold e abordagem |
| Superpowers: writing-plans | Plano estruturado | Criacao do plano aprovado |
| Superpowers: executing-plans | Execucao do plano | Implementacao do scaffold |

## Stack Tecnica Planejada

| Ferramenta | Papel | Status |
|---|---|---|
| Open WebUI | UI local, chat, Knowledge/RAG | A instalar/configurar |
| Docker | Container runtime para Open WebUI | Verificado: 29.2.0 |
| Ollama | Runtime local de modelos | Verificado: 0.21.0 |
| Obsidian | Navegacao do vault Markdown | Opcional para leitura humana |
| Git/GitHub | Versionamento e entrega | A inicializar/configurar |

## Modelos De Benchmark

| Modelo | Limite | Funcao | Status |
|---|---:|---|---|
| Qwen2.5 0.5B Instruct (`qwen2.5:0.5b`) | <=1B | Baseline leve | Disponivel e baixado localmente |
| Gemma 3 1B IT (`gemma3:1b`) | <=1B | Modelo no teto permitido | Disponivel e baixado localmente |
| Llama 3.2 1B Instruct (`llama3.2:1b`) | <=1B | Baseline popular 1B | Disponivel e baixado localmente |

## Comandos De Execucao

```powershell
ollama run qwen2.5:0.5b
ollama run gemma3:1b
ollama run llama3.2:1b
```

Open WebUI recomendado via Docker com Ollama no host:

```powershell
docker run -d -p 3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

## Transparencia

A execucao local dos modelos, screenshots e avaliacao final devem ser validadas pelo aluno. O agente apoia scaffolding, documentacao, organizacao e sugestoes tecnicas.
