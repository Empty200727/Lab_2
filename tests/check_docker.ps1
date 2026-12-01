# Запуск из корня проекта: pwsh -File tests/check_docker.ps1
$ErrorActionPreference = "Stop"
$root = (Resolve-Path "$PSScriptRoot/..").Path
$output = New-Item -ItemType Directory -Force -Path "$root/results"
docker build -t particle-lab $root
if ($LASTEXITCODE) { exit $LASTEXITCODE }
docker run --rm -v "${root}/tests:/app/tests:ro" particle-lab python -m pytest -q
if ($LASTEXITCODE) { exit $LASTEXITCODE }
"4" | docker run --rm -i -v "${output}:/app/results" particle-lab
if ($LASTEXITCODE) { exit $LASTEXITCODE }
foreach ($name in "history.sqlite3", "latest.xls") {
    if ((Get-Item -LiteralPath "$output/$name").Length -eq 0) {
        throw "Пустой файл результата: $name"
    }
}
