# Convert the Complete Journey R data files (read-only, data/raw/completejourney) to parquet in data/interim.
# Run from the project root: Rscript --vanilla code/s00_convert.R
# No values are changed; dates are written as ISO strings and timestamps as local store time (America/New_York, the
# time zone stored in the source object), so that each transaction keeps its local calendar date.
raw <- "data/raw/completejourney"
out <- "data/interim"
dir.create(out, showWarnings = FALSE)
tabs <- c("campaign_descriptions", "campaigns", "coupon_redemptions", "coupons", "demographics", "products")
for (t in tabs) {
  e <- new.env()
  load(file.path(raw, paste0(t, ".rda")), envir = e)
  df <- as.data.frame(get(t, envir = e))
  for (v in names(df)) {
    if (inherits(df[[v]], "Date")) df[[v]] <- format(df[[v]], "%Y-%m-%d")
    if (is.factor(df[[v]])) df[[v]] <- as.character(df[[v]])
  }
  nanoparquet::write_parquet(df, file.path(out, paste0(t, ".parquet")))
  cat(t, nrow(df), "rows\n")
}
tr <- as.data.frame(readRDS(file.path(raw, "transactions.rds")))
cat("transactions tz:", attr(tr$transaction_timestamp, "tzone"), "\n")
tr$transaction_timestamp <- format(tr$transaction_timestamp, "%Y-%m-%d %H:%M:%S", tz = "America/New_York")
for (v in names(tr)) if (is.factor(tr[[v]])) tr[[v]] <- as.character(tr[[v]])
nanoparquet::write_parquet(tr, file.path(out, "transactions.parquet"))
cat("transactions", nrow(tr), "rows\n")
