import json

def csv_to_records(text):
    data = []
    lines = text.strip().split('\n')
    if not lines:
        return data
    
    headers = lines[0].split(',')
    
    for line in lines[1:]:
        values = line.split(',')
        record = {}
        for i in range(len(headers)):
            if i < len(values):
                record[headers[i]] = values[i]
        data.append(record)
    return data

def parse_settings(lines):
    records = {}
    current_key = None
    
    for line in lines:
        line = line.strip()
        
        if not line or line.startswith('#'):
            continue
            
        if line.startswith('-'):
            item = line[1:].strip()
            if current_key:
                if current_key not in records:
                    records[current_key] = []
                records[current_key].append(item)
        else:
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip()
                value = value.strip()
                
                if not value:
                    records[key] = []
                    current_key = key
                else:
                    if value == 'true':
                        records[key] = True
                    elif value == 'false':
                        records[key] = False
                    else:
                        try:
                            if '.' in value:
                                records[key] = float(value)
                            else:
                                records[key] = int(value)
                        except ValueError:
                            records[key] = value
                    current_key = None
    return records

def merge_by_key(rows, extra, key='id'):
    merged_rows = []
    for row in rows:
        new_row = row.copy()
        row_id = row.get(key)
        if row_id in extra:
            new_row.update(extra[row_id])
        merged_rows.append(new_row)
    return merged_rows

def records_to_json(records):
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)









