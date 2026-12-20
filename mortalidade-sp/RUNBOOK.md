# Publicação do pacote piloto

1. No OneDrive, compare o `manifest.csv` com `cidados/dataverse/entregas/2026-12/file_comparison.csv` e os arquivos de `cidados/datasets/dataverse/sp-mortalidade-distritos`. Compare também o MD5 dos arquivos preparados com `local_md5` da entrega. A cópia da planilha de comparação em alguns checkouts do Git tem hashes anteriores para sete arquivos. O pacote deve ter 30 arquivos de tabelas, `Documentacao.xlsx` e `README.txt`. `Metadados - Indicadores de Mortalidade.xlsx` é uma planilha administrativa e fica fora da publicação.
2. Confirme a licença aplicável, a autorização para distribuição pública no GitHub, a versão atual do DOI `10.60873/FK2/CDXI9B` e quais arquivos ainda faltam. Registre essas evidências na revisão.
3. Confirme os 32 hashes SHA-256 do `manifest.csv`, as contagens de `row_counts.csv` e o limite de tamanho de cada arquivo. Revise `RELEASE_NOTES.md` e preencha os campos pendentes. Crie uma versão de rascunho com uma tag datada e carregue os arquivos de `assets/`, `manifest.csv` e as notas.
4. Baixe os arquivos do rascunho e compare tamanhos e hashes com o manifesto. Publique a versão. Abra a página em uma sessão sem login e baixe pelo menos um arquivo para confirmar acesso público.
5. A pessoa responsável pela publicação acompanha o DOI. Quando o CDIA publicar as tabelas, compare o conteúdo com este manifesto, atualize o índice de downloads para o DOI e preserve a tag do GitHub para reprodutibilidade.

## Situação do piloto

A distribuição pública no GitHub sob CC0 1.0 foi confirmada para as 30 tabelas e os dois arquivos de documentação deste manifesto. A versão `mortalidade-sp-2026-12-19` foi publicada em 20 de dezembro de 2026 com o pacote completo. O Dataverse respondeu HTTP 503 em todas as tentativas, por isso a lista de arquivos da versão 5.0 não foi conferida. O passo 5 continua pendente.

## Recriar e conferir os arquivos

Na raiz do repositório, informe o caminho da pasta `cidados` no OneDrive. Use Python 3 e R com os pacotes `arrow`, `readxl` e `cli`.

```sh
python3 mortalidade-sp/prepare.py /caminho/para/cidados
Rscript mortalidade-sp/check_counts.R
```

O primeiro comando confere os MD5 com a entrega, monta `assets/` e gera o manifesto SHA-256. O segundo confere as contagens de linhas, os nomes das colunas e os valores das dimensões entre CSV, Parquet e XLSX.
