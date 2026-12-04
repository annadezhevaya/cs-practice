import json


def csv_to_records(text: str) -> list[dict]:
    lines = text.splitlines()
    if not lines:
        return []
    header = [name.strip() for name in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        if line.strip() == "":
            continue
        values = [value.strip() for value in line.split(",")]
        records.append(dict(zip(header, values)))
    return records


def convert_value(value: str):
    if value in ("true", "yes"):
        return True
    if value in ("false", "no"):
        return False
    number = value[1:] if value.startswith("-") else value
    if number.isdecimal():
        return int(value)
    parts = number.split(".")
    if len(parts) == 2 and parts[0].isdecimal() and parts[1].isdecimal():
        return float(value)
    return value


def parse_settings(lines: list[str]) -> dict:
    result = {}
    list_key = None
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        if line == "-" or line.startswith("- "):
            if list_key is not None:
                result[list_key].append(convert_value(line[1:].strip()))
        elif ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            if value:
                result[key] = convert_value(value)
                list_key = None
            else:
                result[key] = []
                list_key = key
    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []
    for row in rows:
        addition = extra.get(str(row[key]), {}) if key in row else {}
        result.append({**addition, **row})
    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
