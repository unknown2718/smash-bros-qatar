# Smash Bros Qatar — Master Project Repository

Master repository for **Smash Bros Restaurant (مطعم سماش بروز)** at Qatar Sports Club (QSC) Gate 4, Al Dafna, Doha.

## Structure
- `POS/` — Local FastAPI + SQLite kiosk POS system (`POS/data/smashbros_pos.db` included; rebuild `.venv` via `python -m venv .venv && pip install -r requirements.txt`)
- `POS-Web/` — Web POS frontend/API deployed on Vercel (pull env secrets via `vercel env pull` after linking)
- `Automation/` — Daily POS variance reporter, Foodics menu catalog CSV (`foodics_menu_catalog_import.csv`), and operational scripts
- `Official Docs/` — CR, Tax Card, AOA, QSC tenancy, and municipal certificates
- `menue/`, `packaging/`, `patio/`, `Logo/`, `media/` — Storefront menus, packaging specs, patio renders, brand assets, and site photos
- `SmashBros_50k_Startup_Budget.xlsx` & `SmashBros_Master_Operations_Hub.html` — Exported master financial workbook & operations dashboard

## Live Cloud Resources
- **Master Google Sheet:** `https://docs.google.com/spreadsheets/d/1mPEyvq9VxJtvFEANPQJdE7T7bOBkcP3Y_2aESJ0f9Rs/edit`
- **Google Drive Large Assets (>100 MB, excluded by GitHub limit):** `media/Photos-1-001/PXL_20261018_200407549.mp4` (911.6 MB), `media/Photos-1-001.zip` (~1.08 GB), `Logo/Untitled-11.pdf` (146.2 MB)

## Two-Way Google Drive Sync (24/7 Cloud)
- **Workflow:** `.github/workflows/sync-google-drive.yml` runs automatically on every `push` to `main` (GitHub → Drive), every hour via `schedule` (Drive → GitHub), and manually via `workflow_dispatch` (`both`, `drive-to-github`, or `github-to-drive`).
- **Required Secret:** `RCLONE_GDRIVE_TOKEN` in repository Actions secrets (targets Drive folder `18Lbmjn78RdBGnWEUsaHezxB6yXYbDEcd`).
- **Optional OAuth Secrets (Recommended):** `RCLONE_GDRIVE_CLIENT_ID` and `RCLONE_GDRIVE_CLIENT_SECRET` (your own Google Cloud Desktop OAuth credentials to avoid rclone's shared `client_id` rate limits; must be paired with a `RCLONE_GDRIVE_TOKEN` generated using those credentials).
- **Safety Rules:** Uses non-destructive `rclone copy --update --checksum --drive-skip-gdocs --drive-skip-shortcuts` (never `rclone sync`), skips `.env*`/`.venv`/`.git`/`.gsheet`, and enforces a `--max-size 90M` limit (plus a 95 MiB staged-file guard) when pulling from Drive to GitHub so large media assets stay safely in Google Drive.
