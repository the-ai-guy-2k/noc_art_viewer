# N.O.C. Art Viewer MVP

## What this app does

This is a local Flask MVP that accepts a N.O.C. artifact `.zip`, parses its contents, and renders a simple operational dashboard in the browser.  
The dashboard highlights expected file coverage and displays important operational sections when available.

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run locally

```bash
python main.py
```

App URL:

`http://127.0.0.1:5000`

## Run tests

```bash
python -m pytest
```

## MVP scope

- Upload `.zip` artifacts through a simple HTML form.
- Parse archive file list with Python `zipfile`.
- Detect expected N.O.C. files by basename or path suffix.
- Show:
  - artifact filename
  - total file count
  - expected files found/missing
  - operational section content (`current_state`, `active_loops`, `latest_closeout`, `passdown`, `known_issues`, `future_work`)
  - guidance files found
- Handle missing files safely by showing `Not found`.

## Intentionally not included yet

- No database
- No authentication/login
- No React or SPA frontend
- No cloud deployment
- No Docker
- No CI pipeline
- No AI integrations

## Future roadmap

- Add richer filtering/search for file contents.
- Add artifact history and comparisons.
- Add downloadable parse report output.
- Add CI once local test coverage is stable.
