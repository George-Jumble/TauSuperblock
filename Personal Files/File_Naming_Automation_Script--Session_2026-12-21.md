# File_Naming_Automation_Script--Session_2026-12-21.md

**Date**: 2026-12-21  
**Framework**: Live Superblock Cosmology.  
**Status**: Utility script for the global naming rule. Essential locks preserved.

## 1. Plain-language overview

A small Python script is supplied that generates filenames according to the locked global rule:

SessionName_Unique_Descriptive_Title--Session_YYYY-MM-DD.md

The script can be used interactively or called from other tools to produce correctly formatted names for new session files.

## 2. Script

```python
#!/usr/bin/env python3
"""
Automate Superblock session file naming.
Global rule: SessionName_Unique_Descriptive_Title--Session_YYYY-MM-DD.md
"""

from datetime import datetime
import re
import sys

def sanitize(s: str) -> str:
    """Turn a phrase into a safe filename fragment."""
    s = s.strip()
    s = re.sub(r'[^A-Za-z0-9]+', '_', s)
    s = re.sub(r'_+', '_', s)
    return s.strip('_')

def make_filename(session_name: str, descriptive_title: str, date: str = None) -> str:
    """
    Generate a filename under the global rule.
    
    Parameters
    ----------
    session_name : str
        Leading session label (e.g. 'Glueball_Creation_Analysis')
    descriptive_title : str
        Unique content-derived title
    date : str, optional
        Date in YYYY-MM-DD; defaults to today
    """
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    sn = sanitize(session_name)
    dt = sanitize(descriptive_title)
    return f"{sn}_{dt}--Session_{date}.md"

def main():
    if len(sys.argv) >= 3:
        session_name = sys.argv[1]
        descriptive_title = sys.argv[2]
        date = sys.argv[3] if len(sys.argv) > 3 else None
    else:
        session_name = input("Session name: ").strip()
        descriptive_title = input("Unique descriptive title: ").strip()
        date = input("Date (YYYY-MM-DD, empty for today): ").strip() or None
    filename = make_filename(session_name, descriptive_title, date)
    print(filename)

if __name__ == "__main__":
    main()
```

**Key of symbols / functions**

- `sanitize(s)`: converts arbitrary text into a filesystem-safe underscore-separated fragment.
- `make_filename(session_name, descriptive_title, date)`: assembles the full name according to the global rule.
- `datetime.now()`: supplies the current date when none is given.

Plain language: run the script, give it a session name and a short title, and it prints a correctly formatted filename ready for use.

## 3. Usage examples

```bash
python name_session.py Glueball_Creation_Analysis "Hopf Tower Locked"
# → Glueball_Creation_Analysis_Hopf_Tower_Locked--Session_2026-12-21.md

python name_session.py Deriving_Yang-Mills "Continuum Limit OS Positivity" 2026-12-20
# → Deriving_Yang-Mills_Continuum_Limit_OS_Positivity--Session_2026-12-20.md
```

## 4. Summary

Script provided that automates the locked global naming rule. All essential locks preserved.

**Related file**: Global_Naming_Convention_Rule--Session_2026-12-21.md