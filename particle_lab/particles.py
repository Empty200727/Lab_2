"""Массы покоя взяты из CODATA 2022. Все величины заданы в СИ."""

from abc import ABC, abstractmethod
from math import isfinite

PLANCK_CONSTANT = 6.62607015e-34  # Дж·с
SPEED_OF_LIGHT = 299_792_458  # м/с
ELEMENTARY_CHARGE = 1.602176634e-19  # Кл


class Particle(ABC):
    def __init__(self, mass_kg: float, charge_c: float):
        if not isfinite(mass_kg) or mass_kg <= 0:
            raise ValueError("Масса должна быть конечной и положительной.")
        if not isfinite(charge_c):
            raise ValueError("Заряд должен быть конечным.")
        self._mass_kg = mass_kg
        self._charge_c = charge_c

    @property
    def mass_kg(self) -> float:
        return self._mass_kg

    @property
    def charge_c(self) -> float:
        return self._charge_c

    def specific_charge(self) -> float:
        """Удельный заряд с учётом знака, Кл/кг."""
        return self.charge_c / self.mass_kg

    def compton_wavelength(self) -> float:
        """Обычная комптоновская длина волны, м."""
        return PLANCK_CONSTANT / (self.mass_kg * SPEED_OF_LIGHT)

    @abstractmethod
    def __str__(self) -> str:
        """Название частицы для экрана и отчётов."""


class Electron(Particle):
    def __init__(self):
        super().__init__(9.1093837139e-31, -ELEMENTARY_CHARGE)

    def __str__(self) -> str:
        return "Электрон"


class Neutron(Particle):
    def __init__(self):
        super().__init__(1.67492750056e-27, 0.0)

    def __str__(self) -> str:
        return "Нейтрон"


class Proton(Particle):
    def __init__(self):
        super().__init__(1.67262192595e-27, ELEMENTARY_CHARGE)

    def __str__(self) -> str:
        return "Протон"
