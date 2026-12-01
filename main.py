"""Точка входа. Один запуск выполняет один выбранный расчёт."""

import sqlite3
from pathlib import Path

from particle_lab.particles import Electron, Neutron, Particle, Proton
from particle_lab.report import save_xls
from particle_lab.storage import save_history


def choose_particles() -> list[Particle]:
    particles = [Electron(), Neutron(), Proton()]
    print("1 — Электрон   2 — Нейтрон   3 — Протон   4 — Все частицы   0 — Выход")
    while True:
        choice = input("Введите номер: ").strip()
        if choice == "0":
            return []
        if choice == "4":
            return particles
        if choice in ("1", "2", "3"):
            return [particles[int(choice) - 1]]
        print("Введите одно число от 0 до 4.")


def main(output_dir: Path = Path("results")) -> int:
    try:
        particles = choose_particles()
    except (EOFError, KeyboardInterrupt):
        print("\nВвод завершён.")
        return 0
    if not particles:
        return 0

    for p in particles:
        print(f"\n{p} | m = {p.mass_kg:.10e} кг | q = {p.charge_c:.9e} Кл")
        print(f"  Удельный заряд q/m = {p.specific_charge():.6e} Кл/кг")
        print(f"  Комптоновская длина волны = {p.compton_wavelength():.6e} м")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        database = output_dir / "history.sqlite3"
        save_history(database, particles)
        print(f"История сохранена в {database}")
        report = output_dir / "latest.xls"
        save_xls(report, particles)
        print(f"Отчёт сохранён в {report}")
    except (OSError, sqlite3.Error) as error:
        print(f"Ошибка сохранения: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
