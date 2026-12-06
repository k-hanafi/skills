import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "companies.json"


def load() -> list[dict]:
	if not DATA.exists():
		return []
	return json.loads(DATA.read_text())


def save(companies: list[dict]) -> None:
	DATA.parent.mkdir(exist_ok=True)
	DATA.write_text(json.dumps(companies, indent=2))
