import sqlite3
from contextlib import closing

import pytest
import xlrd

from main import choose_particles, main
from particle_lab.particles import Electron, Neutron, Particle, Proton


# Эталоны CODATA 2022 взяты из таблицы независимо от реализации формул.
@pytest.mark.parametrize("kind, ratio, wavelength", [
    (Electron, -1.75882000838e11, 2.42631023538e-12),
    (Neutron, 0.0, 1.31959090382e-15),
    (Proton, 9.5788331430e7, 1.32140985360e-15),
])
def test_reference_values(kind, ratio, wavelength):
    particle = kind()
    assert particle.specific_charge() == pytest.approx(ratio, rel=1e-10, abs=0)
    assert particle.compton_wavelength() == pytest.approx(wavelength, rel=1e-10, abs=0)


def test_abstract_class():
    with pytest.raises(TypeError):
        Particle(1.0, 0.0)


@pytest.mark.parametrize("attribute", ["mass_kg", "charge_c"])
def test_read_only_properties(attribute):
    with pytest.raises(AttributeError):
        setattr(Electron(), attribute, 0.0)


@pytest.mark.parametrize("choice, name", [
    ("1", "Электрон"), ("2", "Нейтрон"), ("3", "Протон"),
])
def test_single_choice(monkeypatch, choice, name):
    monkeypatch.setattr("builtins.input", lambda _: choice)
    assert [str(p) for p in choose_particles()] == [name]


def test_exit_has_no_side_effects(tmp_path, monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert main(tmp_path) == 0
    assert list(tmp_path.iterdir()) == []


def test_console_database_and_excel(tmp_path, monkeypatch, capsys):
    answers = iter(["ошибка", "4", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert main(tmp_path) == 0
    output = capsys.readouterr().out
    assert "Введите одно число" in output
    assert "-1.758820e+11 Кл/кг" in output

    path = tmp_path / "latest.xls"
    with xlrd.open_workbook(path) as book:
        sheet = book.sheet_by_name("Расчёт")
        excel_rows = [sheet.row_values(i) for i in range(1, sheet.nrows)]
    assert [row[0] for row in excel_rows] == ["Электрон", "Нейтрон", "Протон"]
    for row, p in zip(excel_rows, [Electron(), Neutron(), Proton()], strict=True):
        assert row[1:] == [p.mass_kg, p.charge_c, p.specific_charge(),
                           p.compton_wavelength()]

    # Ещё один выбор добавляет строку в историю и обновляет текущий XLS.
    assert main(tmp_path) == 0
    with closing(sqlite3.connect(tmp_path / "history.sqlite3")) as db:
        rows = db.execute("""
            SELECT particle, mass_kg, charge_c, specific_charge_c_per_kg, wavelength_m
            FROM calculations ORDER BY id
        """).fetchall()
    assert rows == [tuple(row) for row in excel_rows] + [tuple(excel_rows[1])]
    with xlrd.open_workbook(path) as book:
        sheet = book.sheet_by_index(0)
        assert sheet.nrows == 2
        assert sheet.row_values(1) == excel_rows[1]


def test_unwritable_destination(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    occupied = tmp_path / "file"
    occupied.write_text("занято", encoding="utf-8")
    assert main(occupied) == 1
    assert "Ошибка сохранения" in capsys.readouterr().out
