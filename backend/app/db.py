import json
from pathlib import Path

DB_FILE = Path(__file__).parent.parent / "data_store.json"

def _load():
    if not DB_FILE.exists():
        DB_FILE.write_text(json.dumps({"users": [], "reports": []}))
    return json.loads(DB_FILE.read_text())

def _save(data):
    DB_FILE.write_text(json.dumps(data, indent=2))

# user helpers

def add_user(user):
    data = _load()
    data['users'].append(user)
    _save(data)

def find_user_by_login(login):
    data = _load()
    for u in data['users']:
        if u['login'] == login:
            return u
    return None

def add_report(report):
    data = _load()
    data['reports'].append(report)
    _save(data)

def get_reports_for_investor(investor_login):
    data = _load()
    return [r for r in data['reports'] if r.get('investor') == investor_login]