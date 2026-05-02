# Git Layout

## Alvo Remoto

Repositorio informado: https://github.com/diegoluchetti/te-251.git

## Politica De Layout

O conteudo deste exercicio deve ficar sob uma pasta especifica `rag-exercicio` no repositorio `te-251`.

Como o workspace local atual ja se chama `rag-exercicio`, antes do commit/push sera necessario confirmar se o git root deve ser:

1. `C:\Users\Administrator\Documents\te-251` com `rag-exercicio/` como subpasta; ou
2. `C:\Users\Administrator\Documents\te-251\rag-exercicio` como repositorio contendo os arquivos diretamente.

Para cumprir literalmente o pedido de pasta especifica no repo `te-251`, a opcao 1 tende a ser preferivel.

## Verificacao Local

Data: 2026-05-02.

- `C:\Users\Administrator\Documents\te-251` nao esta inicializado como repositorio Git.
- `C:\Users\Administrator\Documents\te-251\rag-exercicio` tambem nao esta inicializado como repositorio Git.
- O diretorio pai contem `rag-exercicio/` e PDFs aeronauticos candidatos a corpus, ainda fora de `raw/corpus/`.

## Recomendacao Para Commit Futuro

Inicializar Git em `C:\Users\Administrator\Documents\te-251`, adicionar remote `https://github.com/diegoluchetti/te-251.git` e commitar `rag-exercicio/` como subpasta. Isso atende ao pedido de manter o exercicio em pasta especifica dentro do repositorio `te-251`.
