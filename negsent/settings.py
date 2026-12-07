"""Project paths and configuration."""
from __future__ import annotations

import json
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Paths:
    raw: Path = ROOT / "data" / "raw"
    prepared: Path = ROOT / "data" / "prepared"
    models: Path = ROOT / "artifacts" / "models"
    predictions: Path = ROOT / "outputs" / "predictions"
    tables: Path = ROOT / "outputs" / "tables"
    reports: Path = ROOT / "outputs" / "reports"

    def ensure(self) -> "Paths":
        for p in (self.raw, self.prepared, self.models, self.predictions, self.tables, self.reports):
            p.mkdir(parents=True, exist_ok=True)
        return self


PATHS = Paths()


def load_config(path: Path = ROOT / "config.toml") -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def write_json(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2), encoding="utf-8")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))
