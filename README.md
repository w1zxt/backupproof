# BackupProof

## Русский

Проверка резервных копий ZIP без распаковки: CRC, SHA-256, безопасные пути, лимиты размеров и сравнение с ранее сохранённым манифестом. Не заменяет полноценное тестовое восстановление.

Python 3.11+. Запуск:

```bash
python -m backupproof backup.zip --manifest backup.json
python -m backupproof backup.zip --compare backup.json
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Verify ZIP backups without extracting: CRC, SHA-256, safe member paths, size limits and comparison to a previous manifest. Not a substitute for application-level restore testing.

Python 3.11+. Usage:

```bash
python -m backupproof backup.zip --manifest backup.json
python -m backupproof backup.zip --compare backup.json
```

Tests: `python -m unittest discover -s tests -v`.
