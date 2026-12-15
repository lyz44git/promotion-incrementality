# Data

Neither dataset is redistributed here. Download both datasets to the paths below. The code treats `data/raw/` as
read-only.

## A. Hillstrom (2008) e-mail test

- Source: Kevin Hillstrom links to the CSV in his MineThatData blog post of 20 March 2008, "The MineThatData E-Mail
  Analytics And Data Mining Challenge"
  (https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html).
- File: `http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv`
- Save as: `data/raw/hillstrom/hillstrom_2008.03.20.csv` (64,001 lines including the header; 3,964,977 bytes)
- SHA-256: `0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece`
- Terms: posted publicly for an open analytics challenge; no license is stated. Used here for analysis only.
- Checked 2026-12-13: the post describes customers randomly assigned, one third each, to a men's e-mail, a women's
  e-mail or no e-mail, with outcomes tracked for two weeks.
- Checked again 2026-12-14: the post describes each e-mail only by the merchandise it featured (men's or women's),
  mentions no discount or offer, and does not name the retailer or its country. The file has one row per customer
  and no dates.

## B. The Complete Journey (84.51°)

- Source: the GitHub data folder of the CRAN package `completejourney` 1.1.1
  (https://github.com/bradleyboehmke/completejourney/tree/master/data). The package (license CC0) states that the
  data originate from the 84.51° Complete Journey 2.0 source files. The original 84.51° page
  (https://www.8451.com/area51) redirected to the company home page when checked on 2026-12-13, so no separate
  84.51° terms could be read. The full transaction file is the one the package's `get_transactions()` downloads.
- This analysis does not use the two-year version of The Complete Journey that dunnhumby distributes through its
  Source Files page. Access to that version requires registration and acceptance of terms limiting use to research or
  non-commercial purposes.
- Files, saved under `data/raw/completejourney/`:

| File | Bytes | SHA-256 |
|---|---|---|
| `campaign_descriptions.rda` | 496 | `601bd17ea1a6de92cc288f393164813fbaf293b997d44054dcf1f3ebbe8dacee` |
| `campaigns.rda` | 8,264 | `33c7b3dc1bc722d465f97416fb1327c6a9a640190e464c73e354bce8c001a772` |
| `coupon_redemptions.rda` | 8,370 | `4b68148175ed19300bb2615d68d1a0300a5f971db3240819ab5d92e5919e1598` |
| `coupons.rda` | 324,969 | `4d87effce5b8813c0934b581a83292707347577743320ca746878de89cc16f34` |
| `demographics.rda` | 4,237 | `8b80455bc841003b64e47f5e5c2221f6093b995e923d59e72a1f852c7e268980` |
| `products.rda` | 869,019 | `a80c6df33623b4af296ae9f317a6647e369db7e8ce7e7baed0e1bf44b9d979e5` |
| `transactions.rds` | 12,775,661 | `1fa0700033f1e5d9bb6b09e2be063d8d68474d346e95c50f2833e09d083e0007` |

The six `.rda` files are byte-identical to those in the CRAN source tarball `completejourney_1.1.1.tar.gz` (checked
2026-12-13 and again 2026-12-14). The full transaction file `transactions.rds` is not in the tarball.

```bash
mkdir -p data/raw/completejourney data/raw/hillstrom
for f in campaign_descriptions.rda campaigns.rda coupon_redemptions.rda coupons.rda demographics.rda products.rda transactions.rds; do
  curl -sL --fail "https://github.com/bradleyboehmke/completejourney/raw/master/data/$f" -o "data/raw/completejourney/$f"
done
curl -sL --fail "http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv" -o data/raw/hillstrom/hillstrom_2008.03.20.csv
shasum -a 256 data/raw/*/*
```

`code/s00_convert.R` writes parquet copies to `data/interim/`; `code/b1_build_panel.py` writes the analysis panel to
`data/derived/`.
