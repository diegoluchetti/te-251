# Runtime Local

## Objetivo

Executar o projeto em maquina local com Open WebUI como interface principal e Ollama como runtime dos modelos.

## Estado Verificado

Data: 2026-05-02.

| Item | Valor verificado | Observacao |
|---|---|---|
| SO | Windows 10/11 | Workspace em `C:\Users\Administrator\Documents\te-251\rag-exercicio` |
| Docker | 29.2.0 | Disponivel localmente |
| Ollama | 0.21.0 | Disponivel localmente |
| Open WebUI | Container `open-webui` saudável em `http://localhost:3000` | HTTP 200 verificado |

## Instalacao Recomendada

Como Ollama ja esta instalado no host, a opcao recomendada e subir Open WebUI em Docker conectado ao Ollama local:

```powershell
docker run -d -p 3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  --name open-webui `
  --restart always `
  ghcr.io/open-webui/open-webui:main
```

Motivos:

- Mantem Ollama no host, facilitando `ollama list`, `ollama pull` e verificacao dos modelos.
- Usa volume Docker `open-webui:/app/backend/data`, preservando Knowledge, usuarios e configuracoes.
- Segue caminho oficial de Docker para Open WebUI com Ollama externo.

## Verificacoes A Coletar

1. Acessar `http://localhost:3000`. Verificado: HTTP 200.
2. Conferir conexao Ollama em Admin Settings > Connections. Validacao tecnica: container enxerga `http://host.docker.internal:11434/api/tags` com 24 modelos.
3. Tirar screenshot da tela de conexoes/modelos em `raw/screenshots/`.
4. Registrar no relatorio:
   - versao Docker;
   - versao Ollama;
   - imagem/tag Open WebUI;
   - metodo de inicializacao.

## Execucao Realizada

Data: 2026-05-02.

1. Docker Desktop estava instalado, mas daemon nao estava rodando.
2. Docker Desktop foi iniciado.
3. Container `open-webui` ja existia e foi iniciado, sem duplicar container.
4. Healthcheck chegou a `healthy`.
5. `http://localhost:3000` respondeu HTTP 200.
6. Host Ollama listou 24 modelos via API.
7. Container Open WebUI tambem acessou Ollama e listou 24 modelos.

## Referencias

- Open WebUI Quick Start: https://docs.openwebui.com/getting-started/quick-start/
- Open WebUI + Ollama: https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/
