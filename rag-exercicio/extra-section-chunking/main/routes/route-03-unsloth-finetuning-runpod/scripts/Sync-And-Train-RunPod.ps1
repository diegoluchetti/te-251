#Requires -Version 5.1
<#
.SYNOPSIS
  Sincroniza a pasta desta rota (scripts, configs, harness, requirements) + sft_v1.jsonl
  para um Pod RunPod e opcionalmente corre train_lora.py por SSH.

.DESCRIPTION
  Requer cliente OpenSSH (ssh, scp) instalado no Windows — normalmente ja disponivel.
  Nao envia API keys; so SSH. Cria directorios remotos antes do scp.

.PARAMETER SshTarget
  user@host (ex.: root@123.45.67.89) — usar o comando que a RunPod mostra para SSH.

.PARAMETER SshPort
  Porta SSH (RunPod usa porta mapeada; nao e sempre 22).

.PARAMETER IdentityFile
  Caminho opcional para chave privada (-i).

.PARAMETER RemoteWorkspace
  Directorio pai no remoto; a pasta route-03-unsloth-finetuning-runpod e criada dentro dele pelo scp -r.

.PARAMETER TrainConfigRemote
  Caminho absoluto no remoto do YAML (defeito: .../route-03-unsloth-finetuning-runpod/train.local.yaml).

.PARAMETER LocalTrainConfig
  Se definido, faz scp deste ficheiro local para TrainConfigRemote antes do treino.

.PARAMETER RemotePython
  Interpretador no pod (ex.: python3, python).

.EXAMPLE
  .\Sync-And-Train-RunPod.ps1 -SshTarget "root@1.2.3.4" -SshPort 22142 `
    -IdentityFile "$env:USERPROFILE\.ssh\id_ed25519" `
    -RemoteWorkspace "/workspace/te251-r3" `
    -LocalTrainConfig "C:\path\to\train.local.yaml"
#>
param(
    [Parameter(Mandatory = $true)]
    [string] $SshTarget,
    [int] $SshPort = 22,
    [string] $IdentityFile = "",
    [string] $RemoteWorkspace = "/workspace/te251-r3",
    [string] $TrainConfigRemote = "",
    [string] $LocalTrainConfig = "",
    [string] $RemotePython = "python3",
    [switch] $SkipSync,
    [switch] $SkipTrain,
    [switch] $DryRun
)

$ErrorActionPreference = "Stop"

$Route3Root = Resolve-Path (Join-Path $PSScriptRoot "..")
$Route3Leaf = Split-Path $Route3Root -Leaf
$RemoteRoute3 = "$($RemoteWorkspace.TrimEnd('/'))/$Route3Leaf"
$SftPath = Join-Path $Route3Root "data\generated\sft_v1.jsonl"

if (-not $TrainConfigRemote) {
    $TrainConfigRemote = "$RemoteRoute3/train.local.yaml"
}

function Build-SshArgs {
    param([string[]]$Extra)
    $a = @("-p", "$SshPort", "-o", "StrictHostKeyChecking=accept-new")
    if ($IdentityFile) {
        $a += @("-i", $IdentityFile)
    }
    $a += $Extra
    return $a
}

function Build-ScpArgs {
    $a = @("-P", "$SshPort")
    if ($IdentityFile) {
        $a += @("-i", $IdentityFile)
    }
    return $a
}

$sshBase = Build-SshArgs @($SshTarget)
$scpBase = Build-ScpArgs

if (-not $SkipSync) {
    if (-not (Test-Path $SftPath)) {
        Write-Warning "Nao encontrado: $SftPath — gera com export_sft_jsonl.py antes do sync."
    }
    $mkdirCmd = "mkdir -p ""$RemoteWorkspace"" && mkdir -p ""$RemoteRoute3/data/generated"" && chmod -R u+rwX ""$RemoteWorkspace"" 2>/dev/null || true"
    if ($DryRun) {
        Write-Host "[dry-run] ssh $($sshBase -join ' ') $mkdirCmd"
    }
    else {
        & ssh @sshBase $mkdirCmd
        if ($LASTEXITCODE -ne 0) { throw "ssh mkdir falhou (exit $LASTEXITCODE)" }
    }

    if ($DryRun) {
        Write-Host "[dry-run] scp $($scpBase -join ' ') -r ""$Route3Root"" ${SshTarget}:$RemoteWorkspace/"
    }
    else {
        & scp @scpBase -r $Route3Root "${SshTarget}:${RemoteWorkspace}/"
        if ($LASTEXITCODE -ne 0) { throw "scp route-3 falhou (exit $LASTEXITCODE)" }
    }

    if (Test-Path $SftPath) {
        if ($DryRun) {
            Write-Host "[dry-run] scp $($scpBase -join ' ') ""$SftPath"" ${SshTarget}:$RemoteRoute3/data/generated/sft_v1.jsonl"
        }
        else {
            & scp @scpBase $SftPath "${SshTarget}:$RemoteRoute3/data/generated/sft_v1.jsonl"
            if ($LASTEXITCODE -ne 0) { throw "scp sft_v1 falhou (exit $LASTEXITCODE)" }
        }
    }

    if ($LocalTrainConfig) {
        if (-not (Test-Path $LocalTrainConfig)) { throw "LocalTrainConfig nao existe: $LocalTrainConfig" }
        if ($DryRun) {
            Write-Host "[dry-run] scp $($scpBase -join ' ') ""$LocalTrainConfig"" ${SshTarget}:$TrainConfigRemote"
        }
        else {
            & scp @scpBase $LocalTrainConfig "${SshTarget}:$TrainConfigRemote"
            if ($LASTEXITCODE -ne 0) { throw "scp train config falhou (exit $LASTEXITCODE)" }
        }
    }
}

if (-not $SkipTrain) {
    $remoteTrain = "cd ""$RemoteRoute3"" && $RemotePython scripts/train_lora.py --config ""$TrainConfigRemote"""
    if ($DryRun) {
        Write-Host "[dry-run] ssh $($sshBase -join ' ') $remoteTrain"
    }
    else {
        & ssh @sshBase $remoteTrain
        if ($LASTEXITCODE -ne 0) { throw "train_lora.py falhou no remoto (exit $LASTEXITCODE)" }
    }
}

Write-Host "Concluido."
