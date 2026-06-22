# license_manager

An interactive command-line tool that recommends an open-source license
for your project, much like the license picker GitHub shows when you
create a new repository. You answer a few questions and it suggests the
license that fits best.

## Overview

Run it in a terminal and it asks five questions — whether you allow
commercial use, whether modifications must stay open, whether the project
runs as a network service, whether you need a patent grant, and whether
you prefer something simple. It scores nine common licenses and prints
the best match. From the same menu you can also list licenses, show a
license summary, generate a LICENSE text, and compare two licenses.

A few things I focused on while building it:

- a standard package layout that installs with `pip install .`
- inheritance: `PermissiveLicense` and `CopyleftLicense` extend `License`
- PEP 8, docstrings/doctests, and pytest tests

## Installation

Use a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install .
```

## Quick start

Run the menu and pick a number:

```bash
python -m license_manager
```

You can also use it from Python:

```python
from license_manager import recommend
from license_manager.utils import build_catalog

answers = {
    "allow_commercial": True,
    "share_changes": False,
    "is_network_service": False,
    "needs_patent_grant": False,
    "wants_simple": True,
}
best, score = recommend(answers, build_catalog())[0]
print(best.spdx_id)                   # MIT
print(best.render("Jane Doe", 2026))  # the finished LICENSE text
```

## Features

The menu offers five things:

1. Recommend a license from your answers
2. List every supported license
3. Show one license's permissions / conditions / limitations
4. Generate a LICENSE text for a holder and year
5. Compare two licenses

Supported licenses: MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0,
Unlicense (permissive) and MPL-2.0, LGPL-3.0, GPL-3.0, AGPL-3.0
(copyleft).

## Running the tests

```bash
pip install -r requirements.txt
pytest                          # 14 tests
pycodestyle license_manager/    # style check, no warnings
```

All 14 tests pass and pycodestyle reports no warnings. The captured
output is in [results.md](results.md).

## Author

- Student ID: 202620884
- Name: 이정민
- Course: Python Programming (final project)
- Repository: https://github.com/sidcatkr/license_manager
