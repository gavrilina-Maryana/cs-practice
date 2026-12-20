import csv

def load_music_data(filepath):
    """Читает CSV файл и возвращает список словарей с нужными полями."""
    data = []
    try:
        with open(filepath, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if not row.get('track_genre') or not row.get('popularity'):
                    continue

                date_str = row.get('release_date', row.get('year', ''))
                year = date_str[:4] if date_str else 'Unknown'

                data.append({
                    'genre': row['track_genre'],
                    'popularity': float(row['popularity']),
                    'danceability': float(row['danceability']),
                    'duration_ms': float(row.get('duration_ms', 0)),
                    'year': year
                })
    except FileNotFoundError:
        print(f"Ошибка: Файл {filepath} не найден. Убедитесь, что он лежит в папке data/")
        return []
    
    return data

if __name__ == "__main__":
    data = load_music_data('../data/spotify-tracks-dataset-detailed.csv')
    print(f"Загружено строк: {len(data)}")
    if data:
        print("Пример записи:", data[0])