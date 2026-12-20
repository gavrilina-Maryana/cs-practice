import os
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
from load_data import load_music_data

def analyze_data(data):
    if not data:
        return

    total_rows = len(data)

    avg_popularity = sum(d['popularity'] for d in data) / total_rows

    genre_stats = defaultdict(lambda: {'pop_sum': 0, 'count': 0})
    for d in data:
        genre_stats[d['genre']]['pop_sum'] += d['popularity']
        genre_stats[d['genre']]['count'] += 1
    
    top_genre = ""
    top_genre_pop = 0
    for genre, stats in genre_stats.items():
        avg_pop = stats['pop_sum'] / stats['count']
        if avg_pop > top_genre_pop:
            top_genre_pop = avg_pop
            top_genre = genre

    year_pop = defaultdict(lambda: {'pop_sum': 0, 'count': 0})
    for d in data:
        if d['year'] != 'Unknown':
            year_pop[d['year']]['pop_sum'] += d['popularity']
            year_pop[d['year']]['count'] += 1
            

    genre1, genre2 = 'pop', 'classical'
    g1_avg = (genre_stats[genre1]['pop_sum'] / genre_stats[genre1]['count']) if genre_stats[genre1]['count'] > 0 else 0
    g2_avg = (genre_stats[genre2]['pop_sum'] / genre_stats[genre2]['count']) if genre_stats[genre2]['count'] > 0 else 0

    total_duration_min = sum(d['duration_ms'] for d in data) / 60000
    avg_duration = total_duration_min / total_rows

    os.makedirs('../results', exist_ok=True)
    with open('../results/answers.txt', 'w', encoding='utf-8') as f:
        f.write(f"Строк в файле: {total_rows}\n")
        f.write(f"Средняя популярность: {avg_popularity:.2f}\n")
        f.write(f"Самый популярный жанр: {top_genre} (Ср. популярность: {top_genre_pop:.2f})\n")
        f.write(f"Средняя длительность трека: {avg_duration:.2f} мин.\n")
        f.write(f"Сравнение популярности {genre1} vs {genre2}: {g1_avg:.2f} vs {g2_avg:.2f}\n")
        
        f.write("\n--- Вывод по годам (первые 5 лет) ---\n")
        sorted_years = sorted([y for y in year_pop.keys() if y.isdigit()])[:5]
        for y in sorted_years:
            avg_y = year_pop[y]['pop_sum'] / year_pop[y]['count']
            f.write(f"{y}: Средняя популярность {avg_y:.2f} (треков: {year_pop[y]['count']})\n")

    print("Файл answers.txt создан в папке results/")

    print("\n--- Работа с NumPy ---")
    popularity_array = np.array([d['popularity'] for d in data])
    print(f"Форма массива: {popularity_array.shape}")
    print(f"Среднее значение: {popularity_array.mean():.2f}, Максимум: {popularity_array.max()}")
    
    above_avg = popularity_array[popularity_array > popularity_array.mean()]
    print(f"Треков с популярностью выше среднего: {len(above_avg)}")

    table = np.array([[d['popularity'], d['danceability']] for d in data[:100]])
    print(f"Форма таблицы (100x2): {table.shape}")
    print("Первые 3 строки:")
    print(table[:3, :])

    print("\n--- Строим графики ---")
    os.makedirs('../charts', exist_ok=True)
  
    if sorted_years:
        years_x = sorted_years
        years_y = [year_pop[y]['pop_sum'] / year_pop[y]['count'] for y in years_x]
        fig, ax = plt.subplots()
        ax.plot(years_x, years_y, marker='o', color='b')
        ax.set_title("Средняя популярность треков по годам")
        ax.set_xlabel("Год")
        ax.set_ylabel("Популярность")
        plt.xticks(rotation=45)
        fig.savefig('../charts/line_popularity.png', dpi=160, bbox_inches='tight')
        plt.close()

    top_10_genres = sorted(genre_stats.items(), key=lambda x: x[1]['pop_sum']/x[1]['count'], reverse=True)[:10]
    gen_names = [g[0] for g in top_10_genres]
    gen_pops = [g[1]['pop_sum']/g[1]['count'] for g in top_10_genres]
    
    fig, ax = plt.subplots()
    ax.bar(gen_names, gen_pops, color='g')
    ax.set_title("Топ-10 жанров по средней популярности")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя популярность")
    plt.xticks(rotation=45)
    fig.savefig('../charts/bar_genres.png', dpi=160, bbox_inches='tight')
    plt.close()

    fig, ax = plt.subplots()
    ax.hist(popularity_array, bins=20, color='orange', edgecolor='black')
    ax.set_title("Распределение популярности треков")
    ax.set_xlabel("Популярность")
    ax.set_ylabel("Количество треков")
    fig.savefig('../charts/hist_popularity.png', dpi=160, bbox_inches='tight')
    plt.close()

    sample = data[:1000]
    x_vals = [d['danceability'] for d in sample]
    y_vals = [d['popularity'] for d in sample]
    fig, ax = plt.subplots()
    ax.scatter(x_vals, y_vals, alpha=0.5)
    ax.set_title("Зависимость популярности от танцевальности")
    ax.set_xlabel("Танцевальность")
    ax.set_ylabel("Популярность")
    fig.savefig('../charts/scatter_dance_pop.png', dpi=160, bbox_inches='tight')
    plt.close()

    print("Графики сохранены в папку charts/")

if __name__ == "__main__":
    filepath = '../data/spotify-tracks-dataset-detailed.csv'
    data = load_music_data(filepath)
    analyze_data(data)