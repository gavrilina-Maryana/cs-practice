import os
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
from load_data import load_music_data

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "spotify-tracks-dataset-detailed.csv")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")


def analyze_data(data):
    if not data:
        print("Данные не загружены.")
        return

    total_rows = len(data)

    avg_popularity = sum(d["popularity"] for d in data) / total_rows

    genre_stats = defaultdict(lambda: {"pop_sum": 0.0, "dance_sum": 0.0, "count": 0})
    for d in data:
        g = d["genre"]
        genre_stats[g]["pop_sum"] += d["popularity"]
        genre_stats[g]["dance_sum"] += d["danceability"]
        genre_stats[g]["count"] += 1

    top_genre = ""
    top_genre_pop = 0.0
    for genre, stats in genre_stats.items():
        avg_pop = stats["pop_sum"] / stats["count"]
        if avg_pop > top_genre_pop:
            top_genre_pop = avg_pop
            top_genre = genre

    duration_min = [d["duration_ms"] / 60000 for d in data]
    min_d = min(duration_min)
    max_d = max(duration_min)
    bins = np.linspace(min_d, max_d, 11)


    filtered_durations = [
        (d["popularity"], dur)
        for d, dur in zip(data, duration_min)
        if 0.5 <= dur <= 15.0
    ]

    bins = np.arange(0.5, 15.5, 1.0)

    duration_bins_stats = []
    for i in range(len(bins) - 1):
        low, high = bins[i], bins[i + 1]
        subset = [pop for pop, dur in filtered_durations if low <= dur < high]
        if subset:
            center = (low + high) / 2
            avg_p = sum(subset) / len(subset)
            duration_bins_stats.append((center, avg_p, len(subset)))


    genre1, genre2 = "pop", "classical"
    g1_avg = (genre_stats[genre1]["pop_sum"] / genre_stats[genre1]["count"]) if genre_stats[genre1]["count"] > 0 else 0.0
    g2_avg = (genre_stats[genre2]["pop_sum"] / genre_stats[genre2]["count"]) if genre_stats[genre2]["count"] > 0 else 0.0

    total_duration_min = sum(duration_min)
    avg_duration = total_duration_min / total_rows

    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "answers.txt"), "w", encoding="utf-8") as f:
        f.write(f"1. Строк в файле: {total_rows}\n")
        f.write(f"2. Средняя популярность: {avg_popularity:.2f}\n")
        f.write(f"3. Самый популярный жанр: {top_genre} (Ср. популярность: {top_genre_pop:.2f})\n")
        f.write("4. Анализ по длительности (интервалы):\n")
        for center, avg_p, cnt in duration_bins_stats:
            f.write(f"   ~{center:.2f} мин: Средняя популярность {avg_p:.2f} (треков: {cnt})\n")
        f.write(f"5. Сравнение популярности жанров {genre1} vs {genre2}: {g1_avg:.2f} vs {g2_avg:.2f}\n")
        f.write(f"6. Средняя длительность трека (вычисляемое поле): {avg_duration:.2f} мин.\n")

    print("Файл answers.txt создан в папке results/")

    print("\n--- Работа с NumPy ---")
    popularity_array = np.array([d["popularity"] for d in data])
    print(f"Форма массива: {popularity_array.shape}")
    print(f"Среднее значение: {popularity_array.mean():.2f}, Максимум: {popularity_array.max()}")

    above_avg = popularity_array[popularity_array > popularity_array.mean()]
    print(f"Треков с популярностью выше среднего: {len(above_avg)}")

    table = np.array([[d["popularity"], d["danceability"]] for d in data[:100]])
    print(f"Форма таблицы (100x2): {table.shape}")
    print("Первые 3 строки таблицы:")
    print(table[:3, :])

    print("\n--- Строим графики ---")
    os.makedirs(CHARTS_DIR, exist_ok=True)

    if duration_bins_stats:
        centers_x = [x[0] for x in duration_bins_stats]
        avgs_y = [x[1] for x in duration_bins_stats]
        fig, ax = plt.subplots()
        ax.plot(centers_x, avgs_y, marker="o", color="b")
        ax.set_title("Средняя популярность по длительности трека")
        ax.set_xlabel("Длительность (мин)")
        ax.set_ylabel("Средняя популярность")
        fig.savefig(os.path.join(CHARTS_DIR, "line_popularity.png"), dpi=160, bbox_inches="tight")
        plt.close()

    top_10_genres = sorted(
        genre_stats.items(),
        key=lambda x: x[1]["pop_sum"] / x[1]["count"],
        reverse=True
    )[:10]
    gen_names = [g[0] for g in top_10_genres]
    gen_pops = [g[1]["pop_sum"] / g[1]["count"] for g in top_10_genres]

    fig, ax = plt.subplots()
    ax.bar(gen_names, gen_pops, color="g")
    ax.set_ylim(bottom=0)
    ax.set_title("Топ-10 жанров по средней популярности")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя популярность")
    plt.xticks(rotation=45, ha="right")
    fig.savefig(os.path.join(CHARTS_DIR, "bar_genres.png"), dpi=160, bbox_inches="tight")
    plt.close()

    fig, ax = plt.subplots()
    ax.hist(popularity_array, bins=20, color="orange", edgecolor="black")
    ax.set_title("Распределение популярности треков")
    ax.set_xlabel("Популярность")
    ax.set_ylabel("Количество треков")
    fig.savefig(os.path.join(CHARTS_DIR, "hist_popularity.png"), dpi=160, bbox_inches="tight")
    plt.close()

    sample = data[:1000]
    x_vals = [d["danceability"] for d in sample]
    y_vals = [d["popularity"] for d in sample]
    fig, ax = plt.subplots()
    ax.scatter(x_vals, y_vals, alpha=0.5)
    ax.set_title("Зависимость популярности от танцевальности")
    ax.set_xlabel("Танцевальность")
    ax.set_ylabel("Популярность")
    fig.savefig(os.path.join(CHARTS_DIR, "scatter_dance_pop.png"), dpi=160, bbox_inches="tight")
    plt.close()

    print("Графики сохранены в папку charts/")


if __name__ == "__main__":
    data = load_music_data(DATA_FILE)
    analyze_data(data)        