"""История расчётов в SQLite. Один выбор пользователя — одна транзакция."""

import sqlite3
from contextlib import closing
from pathlib import Path

from .particles import Particle


def save_history(path: Path, particles: list[Particle]) -> None:
    rows = [(str(p), p.mass_kg, p.charge_c, p.specific_charge(),
             p.compton_wavelength()) for p in particles]
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY,
                created_utc TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                particle TEXT NOT NULL,
                mass_kg REAL NOT NULL,
                charge_c REAL NOT NULL,
                specific_charge_c_per_kg REAL NOT NULL,
                wavelength_m REAL NOT NULL
            )
        """)
        db.executemany("""
            INSERT INTO calculations
                (particle, mass_kg, charge_c, specific_charge_c_per_kg, wavelength_m)
            VALUES (?, ?, ?, ?, ?)
        """, rows)
