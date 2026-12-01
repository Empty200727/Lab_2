"""Экспорт текущего расчёта в двоичную книгу Excel 97–2003."""

from pathlib import Path
from tempfile import NamedTemporaryFile

import xlwt

from .particles import Particle


def save_xls(path: Path, particles: list[Particle]) -> None:
    book = xlwt.Workbook()
    sheet = book.add_sheet("Расчёт")
    titles = ("Частица", "Масса, кг", "Заряд, Кл", "q/m, Кл/кг", "Длина волны, м")
    heading = xlwt.easyxf("font: bold on")
    scientific = xlwt.easyxf(num_format_str="0.000000E+00")
    for col, title in enumerate(titles):
        sheet.write(0, col, title, heading)
        sheet.col(col).width = 20 * 256
    for row, p in enumerate(particles, start=1):
        sheet.write(row, 0, str(p))
        numbers = (p.mass_kg, p.charge_c, p.specific_charge(), p.compton_wavelength())
        for col, value in enumerate(numbers, start=1):
            sheet.write(row, col, value, scientific)

    # Сначала готовим целую книгу, затем заменяем предыдущий отчёт.
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        temporary_path = Path(tmp.name)
    try:
        book.save(str(temporary_path))
        temporary_path.replace(path)
    finally:
        temporary_path.unlink(missing_ok=True)
