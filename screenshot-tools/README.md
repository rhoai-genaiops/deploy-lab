# Screenshot tools

Playwright scripts used to retake the course screenshots for OpenShift 5 / OpenShift AI 3.6 (Dec 2026, cluster `sjwz6`, user1).

## Setup

```bash
python3 -m venv /tmp/shots-venv
/tmp/shots-venv/bin/pip install playwright pillow pyyaml
/tmp/shots-venv/bin/playwright install chromium
```

- Put the user's password in `/tmp/sj-u1pw` (read by `lib.login()`; never printed). Don't commit it.
- Edit `D` (cluster apps domain) at the top of `scripts/lib.py` for a new cluster.
- `lib.py` keeps the browser session in `/tmp/shots/sj/state.json` (contains cookies: don't commit it).
- Scripts write to `/tmp/shots/sj/chN/`; copy approved shots into `lab-instructions/docs/<chapter>/images/`.

## Conventions (see `lib.py`)

- 1500x850 viewport, 2x scale, light mode, en-US locale.
- `boxes(page, [locators])` draws red boxes; `shot(page, path)` takes the screenshot and removes the boxes.
- `fixnum()` (called by `shot`) turns number inputs into text inputs so macOS renders them; re-locate number fields afterwards with `input[aria-label="Input"]`.
- `TextBox(locator)` boxes just the text of an element.
- Monaco editors (console Helm YAML, MCP deploy): set content with `window.monaco.editor.getModels()[0].setValue(...)`, typing auto-indents.
- Grafana: add `?theme=light`.
- `hu.py`: console Helm upgrade with a full YAML (optionally screenshot with boxed lines). It clicks **Upgrade**, so it changes the release.

## Scripts

`scripts/` has one file per capture step, named roughly by chapter (e.g. `w*.py` ch9, `x*.py` ch10, `m*.py` ch11, `f*.py` ch12). `PROGRESS.md` is the log of what was captured and the findings.

`helpers/`:
- `nb2py.py`: converts a notebook to a script (pip/env/bash magics handled, `<USER_NAME>` replaced) to run headless in the workbench, where nbconvert/nbclient are not installed.
- `runnb.py`: runs a notebook with nbclient where it is available.
- `be_t*.py`, `nemo_t.py`: quick checks of the Canopy backend (summarization, guardrails chat, student assistant, Socratic tutor) and NeMo from inside the workbench.
