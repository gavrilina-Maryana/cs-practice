import csv
import os


def load_music_data(filepath):
    data = []
    try:
        with open(filepath, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                genre = row.get("track_genre")
                pop = row.get("popularity")
                dance = row.get("danceability")
                if not genre or not pop or not dance:
                    continue
                try:
                    data.append({
                        "genre": genre.strip(),
                        "popularity": float(pop),
                        "danceability": float(dance),
                        "duration_ms": float(row.get("duration_ms") or 0),
                    })
                except ValueError:
                    continue
    except FileNotFoundError:
        print(f"Ошибка: Файл {filepath} не найден.")
        return []
    return data