manifest <- read.csv("mortalidade-sp/manifest.csv")
tables <- manifest[
  grepl(
    "^(serie_temporal_distrito|recorte_2019|tendencia_risco_relativo|mortalidade_materna)/",
    manifest$source_path
  ),
]
source_stems <- tools::file_path_sans_ext(tables$source_path)
dimensions <- c(
  "distrito",
  "ds_nome",
  "ano",
  "illness",
  "sex",
  "age_group",
  "cid10_causa",
  "faixa_etaria_alt",
  "indicador",
  "raca_cor"
)
results <- lapply(unique(source_stems), function(stem) {
  group <- tables[source_stems == stem, ]
  asset <- function(extension) {
    group$asset[endsWith(group$asset, paste0(".", extension))]
  }
  path <- function(extension) {
    file.path("mortalidade-sp/assets", asset(extension))
  }
  copies <- list(
    csv = read.csv(path("csv"), check.names = FALSE),
    parquet = arrow::read_parquet(path("parquet")),
    xlsx = readxl::read_excel(path("xlsx"))
  )
  keys <- intersect(dimensions, names(copies$csv))
  reference_keys <- lapply(copies$csv[keys], as.character)
  for (format in c("parquet", "xlsx")) {
    copy <- copies[[format]]
    if (
      !identical(names(copy), names(copies$csv)) ||
        !identical(lapply(copy[keys], as.character), reference_keys)
    ) {
      cli::cli_abort(
        "Columns or dimension values differ for {stem} in {format}."
      )
    }
  }
  counts <- vapply(copies, nrow, integer(1))
  return(data.frame(
    table = stem,
    csv = counts[["csv"]],
    parquet = counts[["parquet"]],
    xlsx = counts[["xlsx"]]
  ))
})
results <- do.call(rbind, results)
write.csv(results, "mortalidade-sp/row_counts.csv", row.names = FALSE)
if (any(results$csv != results$parquet | results$csv != results$xlsx)) {
  cli::cli_abort("Row counts differ between formats. See row_counts.csv.")
}
cli::cli_inform(
  "Row counts, column names, and dimension values agree for {nrow(results)} tables."
)
