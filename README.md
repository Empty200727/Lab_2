# Калькулятор свойств частиц

Лабораторная работа № 2 «Модули и пакеты Python. ООП». Вариант **13**, сложность **Well-done («отлично»)**. Программа вычисляет удельный заряд и комптоновскую длину волны электрона, нейтрона и протона. Вводится только номер пункта меню. Масса покоя и заряд однозначно определены выбором частицы.

[Отчёт (PDF)](report/lab2.pdf) · [Отчёт в Word](report/ЛР2_Б.ПИН.РИС.24.06_МаматовМГ.docx)

## Запуск в Windows

В PowerShell из корня проекта выполните команды. Нужен Python 3.10 или новее.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Введите **4**, чтобы сравнить все частицы. Пункты **1**, **2**, **3** выполняют отдельный расчёт для электрона, нейтрона и протона соответственно. **0** завершает программу. При опечатке меню снова запрашивает число.

| Частица | Удельный заряд, Кл/кг | Комптоновская длина волны, м |
|---|---:|---:|
| Электрон | −1,758820 × 10¹¹ | 2,426310 × 10⁻¹² |
| Нейтрон | 0 | 1,319591 × 10⁻¹⁵ |
| Протон | +9,578833 × 10⁷ | 1,321410 × 10⁻¹⁵ |

После расчёта программа добавляет по строке на частицу в `results/history.sqlite3` и записывает текущую выборку в `results/latest.xls`. При повторном запуске книга обновляется. Закройте её в Excel перед следующим расчётом. Если Excel блокирует замену, ранее записанные строки БД сохраняются. На Linux команды аналогичны, путь к интерпретатору окружения — `.venv/bin/python`.

## Как проверить результат

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -c "import sqlite3; db = sqlite3.connect('results/history.sqlite3'); print(*db.execute('SELECT id, particle, wavelength_m FROM calculations ORDER BY id'), sep='\n')"
```

Первую команду можно выполнить до первого расчёта, вторую — после него.

## Запуск в Docker

При работающем Docker выполните из корня проекта в PowerShell:

```powershell
docker build -t particle-lab .
New-Item -ItemType Directory -Force results | Out-Null
docker run --rm -it -v "${PWD}/results:/app/results" particle-lab
```

`docker build` создаёт образ с Python, библиотеками и кодом. При `docker run` ключи `-it` подключают интерактивный терминал. Папка после `-v` связывает результаты с диском компьютера, поэтому файлы доступны после удаления контейнера ключом `--rm`. Полная проверка образа, тестов и записи на диск собрана в [скрипте PowerShell](tests/check_docker.ps1).

## Материалы

- Значения масс, фундаментальных постоянных и контрольных результатов. [Таблица CODATA 2022, NIST](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
- Формулы и обозначения физических величин. [Публикация CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf)
- Устройство модулей, абстрактные классы и работа с БД. [Руководство Python](https://docs.python.org/3/tutorial/modules.html) · [abc](https://docs.python.org/3/library/abc.html) · [sqlite3](https://docs.python.org/3/library/sqlite3.html)
- Параметризованные тесты, формат Excel и сборка образа. [pytest](https://docs.pytest.org/en/stable/how-to/parametrize.html) · [xlwt](https://xlwt.readthedocs.io/en/latest/api.html) · [Dockerfile](https://docs.docker.com/build/concepts/dockerfile/)
