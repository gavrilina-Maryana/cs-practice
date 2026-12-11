from formats import csv_to_records, parse_settings, merge_by_key, records_to_json

# Тест 1
csv_data = "id,город\n1,Азов\n2,Шахты"
print("--- CSV ---")
print(csv_to_records(csv_data))

# Тест 2
yaml_data = [
    "# отчёт",
    "title: Отчёт за март",
    "decimals: 1",
    "active: true",
    "columns:",
    "  - город",
    "  - цена"
]
print("\n--- YAML ---")
print(parse_settings(yaml_data))

# Тест 3
rows = [{"id": "1", "город": "Азов"}, {"id": "2", "город": "Шахты"}]
extra = {"1": {"регион": "Ростовская"}}
print("\n--- MERGE ---")
print(merge_by_key(rows, extra))

# Тест 4
print("\n--- JSON ---")
print(records_to_json(rows))