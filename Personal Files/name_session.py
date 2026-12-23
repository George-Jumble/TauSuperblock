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
