import json

def csv_to_records(text):
    data = []
    lines = text.strip().split('\n')
    if not lines or lines == ['']:
        return data
    
    headers = [h.strip() for h in lines[0].split(',')]
    
    for line in lines[1:]:
        values = [v.strip() for v in line.split(',')]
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
        line = line.split('#')[0].strip()
        
        if not line:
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
            for k, v in extra[row_id].items():
                if k not in new_row:
                    new_row[k] = v
        merged_rows.append(new_row)
    return merged_rows

def records_to_json(records):
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)









