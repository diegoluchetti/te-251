# RunPod: API, SSH e o que dá para automatizar (Route 3)

## Limite importante (Cursor / agente)

Nenhum agente no teu PC pode **criar pods, gastar créditos ou guardar a tua API key** por ti. A API key e o SSH são **teus**; os comandos abaixo são para **correres na tua máquina** ou num script local. Documentação oficial: [RunPod overview](https://docs.runpod.io/overview), [API reference](https://docs.runpod.io/api-reference/overview), [API keys](https://docs.runpod.io/get-started/api-keys).

## Formas de trabalhar (do mais simples ao mais reprodutível)

**Linha recomendada para o TE-251 (treino + agente em paralelo):** secção **C)** — duas janelas Cursor, uma local e outra **Remote SSH** no Pod.

### A) Consola web (manual)

Criar Pod, escolher GPU (ex. A40), arrancar, abrir **Web Terminal** ou **Connect**. Bom para a **primeira** vez.

### B) SSH + cópia de ficheiros (sync pontual / sem Remote SSH)

Depois do Pod a correr, a RunPod mostra comando SSH ou host/porta.

- [Connect to a Pod with SSH](https://docs.runpod.io/pods/configuration/use-ssh)
- [Transfer files](https://docs.runpod.io/pods/storage/transfer-files) (ex. `scp`, `rsync`, SFTP)

Fluxo típico para o TE-251:

1. No **Windows**, podes usar PowerShell `scp` ou WSL, ou o guia de [VS Code / Cursor no Pod](https://docs.runpod.io/pods/configuration/connect-to-ide).
2. Copiar para o remote: pasta `route-03-unsloth-finetuning-runpod/` (scripts + configs) e o ficheiro `data/generated/sft_v1.jsonl` (gerado localmente).
3. No remote: instalar deps + Unsloth, `huggingface-cli login`, editar `train.local.yaml`, correr `train_lora.py` (ver `runbook.md`).

**Armadilha comum (`scp -r`):** se copiares a pasta local `route-03-unsloth-finetuning-runpod` para `root@pod:/workspace/route-03-unsloth-finetuning-runpod` **e essa pasta destino já existir**, o resultado pode ficar **aninhado** (`.../route-03-unsloth-finetuning-runpod/route-03-unsloth-finetuning-runpod/`). Preferir destino `/workspace/` (sem duplicar o nome) ou apagar o destino antes de repetir o `scp -r`.

### C) Cursor — janela local + janela Remote SSH (recomendado)

Em vez de depender só de `scp` em cada ciclo, podes **abrir o Pod como workspace remoto** no Cursor (mesmo padrão que VS Code + extensão **Remote - SSH**). Documentação RunPod: [Connect to a Pod with VSCode or Cursor](https://docs.runpod.io/pods/configuration/connect-to-ide). Instala/configura a extensão se o Cursor pedir; usa o mesmo `user@host` e **porta** que a RunPod mostra para SSH.

**Duas janelas em paralelo (fluxo típico):**

| Janela | Liga a | O agente faz… |
|--------|--------|----------------|
| **1 — Local** | `rag-exercicio` no teu PC | Paper, `export_sft_jsonl.py`, commits, paths Windows |
| **2 — Remote SSH** | Pasta no Pod (ex. `/workspace/te251-r3/route-03-unsloth-finetuning-runpod`) | `pip`, Unsloth, `train_lora.py`, ler logs, `nvidia-smi`; terminal integrado = GPU do Pod |

**Notas práticas:**

- O **agente na janela remota** só vê o sistema de ficheiros **do Pod**; não “salta” sozinho da janela local para a remota — são duas conversas/Contexts **tu** escolhes onde abrir.
- Traz o código para o Pod uma vez: **`git clone`** do repo (se for público/privado com credencial no Pod) ou **um** sync inicial (secção B ou E). Depois editas `train.local.yaml` e scripts **no remoto** como projeto normal.
- O ficheiro `sft_v1.jsonl` pode ser gerado **localmente** (janela 1) e copiado com `scp`/UI uma vez; ou regenerado no Pod se tiveres o mesmo `part25_sections.jsonl` lá.
- **Segredos:** `HF_TOKEN` / `huggingface-cli login` só no Pod (janela 2); não commits.

Esta linha substitui o script de sync para o dia-a-dia; secção **E)** continua útil para disparo pontual a partir do Windows sem Remote SSH.

### D) API REST (criar/gerir Pods por script)

A API pública usa o host **`https://rest.runpod.io/v1`** com autenticação por API key no header (ver documentação exata em [Create a new Pod](https://docs.runpod.io/api-reference/pods/POST/pods.md)).

**Não commites a key.** Exemplo de variável de ambiente só na tua máquina:

```bash
# Linux/macOS/WSL — nunca commitar este ficheiro com valor real
export RUNPOD_API_KEY="rpa_..."   # criar em RunPod → API keys
```

Exemplo mínimo de pedido (o corpo JSON real depende de `gpuTypeId` / template / disco; usa a doc aberta ou gera o JSON a partir da consola “Create Pod” e inspeciona a rede no browser):

```bash
curl -sS -X POST "https://rest.runpod.io/v1/pods" \
  -H "Authorization: Bearer ${RUNPOD_API_KEY}" \
  -H "Content-Type: application/json" \
  -d @pod-create-body.json
```

O ficheiro `pod-create-body.json` deve seguir o schema **`PodCreateInput`** na mesma página da API (GPU vs CPU, `cloudType`, disco, imagem Docker, etc.). Para o primeiro treino Unsloth, costuma ser mais rápido escolher na UI uma imagem **PyTorch + CUDA 12.x** e depois `pip install` do Unsloth, do que montar o JSON à mão.

Outros endpoints úteis (lista na doc): listar pods, start/stop, delete — ver [Pods API](https://docs.runpod.io/api-reference/pods/GET/pods.md).

## E) Automação local: sync + `train_lora.py` por SSH

Scripts no repositório (correr **na tua máquina**, com `ssh`/`scp` no `PATH`):

| Ficheiro | Uso |
|----------|-----|
| `scripts/Sync-And-Train-RunPod.ps1` | Windows PowerShell: envia a pasta `route-03-unsloth-finetuning-runpod/` para `RemoteWorkspace/` no Pod e opcionalmente executa o treino. |
| `scripts/sync_and_train_runpod.sh` | WSL / Linux / Git Bash: mesmo fluxo via variáveis de ambiente (`SSH_TARGET`, `SSH_PORT`, etc.). |

Layout remoto após sync: `$RemoteWorkspace/route-03-unsloth-finetuning-runpod/{scripts,configs,...}` e `data/generated/sft_v1.jsonl` reposto por cima da cópia. O YAML por defeito esperado no remoto: `.../route-03-unsloth-finetuning-runpod/train.local.yaml` (podes enviar a partir do PC com `-LocalTrainConfig` / `LOCAL_TRAIN_CONFIG`).

**Primeira vez no Pod:** ainda precisas de instalar dependências no remoto (ex. `pip install -r requirements-train.txt` + Unsloth + `huggingface-cli login`) — podes fazer isso manualmente uma vez por SSH ou acrescentar ao remoto um `cloud-init`/Docker com isso baked in. O script **não** substitui esse setup.

**Só sincronizar, sem treinar:** `-SkipTrain` (PowerShell) ou `--skip-train` (bash). **Ver comandos:** `-DryRun` / `--dry-run`.

A RunPod documenta [MCP servers](https://docs.runpod.io/get-started/mcp-servers) e [agent skills](https://docs.runpod.io/get-started/agent-skills) para ferramentas tipo Cursor usarem a tua conta **com a tua key**. Isso é **configuração no teu Cursor**, não algo que o repositório TE-251 possa ativar sozinho.

## Onde está o plano de treino depois do Pod estar no ar

Sempre que o Pod existir e tiveres SSH ou terminal web: `harness/runbook.md` (export local já feito → foco em **§2–§6** no remote).
