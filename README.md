# CIDI 3.0 Depression Module — protected web page

Password-protected online version of the offline CIDI 3.0 depression interview and scoring app (PREDICT Year 1, section 4), with DSM-IV and ICD-10 scoring ported from the WMH CAPI SAS programs (`Mjdepepi-capiv20`, `Mjdepdis-capiv19`, `Modepdis-capiv20`, `Mndepdis-capiv20`, `12month-capiv21`).

**Live page:** https://edimansyahabdin.github.io/cidi-depression-offline/

## How the protection works

GitHub Pages only serves static files, so the app is **encrypted**, not hidden behind a server login:

- `index.html` holds the app as AES-256-GCM ciphertext. The key is derived from the password with PBKDF2-SHA256 (600,000 iterations, random salt).
- The page decrypts in the visitor's browser with the Web Crypto API only after the correct password is entered. Nothing is sent to a server.
- The plaintext app, including the CIDI question wording, is **never committed** to this repository.

Because the ciphertext is public, the password is the only protection: keep it long and random, and share it only with study staff.

## Files

| File | Purpose |
|---|---|
| `index.html` | Encrypted app behind a password prompt (served by GitHub Pages) |
| `admin.html` | Browser tool: change the password, or encrypt a new app version |
| `tools/encrypt.py` | Same encryption from the command line (`pip install cryptography`) |
| `tools/gate_template.html` | Password-prompt template used by `encrypt.py` |

## Updating the page

The page is rebuilt automatically from a private source repository. Editing the questions there and committing runs the tests, encrypts the app and replaces `index.html` here within a couple of minutes.

- **Change the password:** update the `PAGE_PASSWORD` secret in the private source repository, then re-run its "Test, encrypt and publish" workflow (Actions tab → Run workflow).
- **`admin.html`** is a manual fallback only. A page uploaded by hand is overwritten by the next automatic publish.

## Data

Interview data are stored only in the browser that runs the page (IndexedDB on `edimansyahabdin.github.io`). They are not uploaded to GitHub and are not shared between devices. Use **Backup (JSON)** and **Export CSV** in the app regularly. Use one browser profile per data-collection device; clearing site data deletes stored interviews.

The diagnostic results inside the app are additionally gated by the researcher PIN set in the app's Settings (default `0000`; change it on first use).
