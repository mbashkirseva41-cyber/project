import numpy as np
from load_data import load_movies


def get_average_rating(movies):
    total = sum(m["rating"] for m in movies)
    return round(total / len(movies), 2)


def get_top_genre(movies):
    counts = {}
    for m in movies:
        g = m["genre"]
        counts[g] = counts.get(g, 0) + 1
    best_genre = max(counts, key=counts.get)
    return best_genre, counts[best_genre]


def count_by_year(movies, target_year):
    return sum(1 for m in movies if m["year"] == target_year)


def compare_directors(movies, dir1, dir2):
    r1 = [m["rating"] for m in movies if m["director"] == dir1]
    r2 = [m["rating"] for m in movies if m["director"] == dir2]
    avg1 = round(sum(r1) / len(r1), 2) if r1 else 0
    avg2 = round(sum(r2) / len(r2), 2) if r2 else 0
    return avg1, avg2


def get_avg_rating_per_minute(movies):
    ratios = [m["rating"] / m["runtime"] for m in movies]
    return round(sum(ratios) / len(ratios), 4)


def get_numpy_stats(movies):
    ratings = np.array([m["rating"] for m in movies])
    runtimes = np.array([m["runtime"] for m in movies])

    high_rated_mask = ratings >= 8.5
    high_rated_count = int(np.sum(high_rated_mask))
    avg_runtime_top = round(float(np.mean(runtimes[high_rated_mask])), 1)

    return [
        "--- Статистика NumPy ---",
        f"Рейтинг: среднее = {np.mean(ratings):.2f}, медиана = {np.median(ratings):.2f}, std = {np.std(ratings):.2f}",
        f"Длительность (мин): min = {np.min(runtimes)}, max = {np.max(runtimes)}, 90-й перцентиль = {np.percentile(runtimes, 90):.1f}",
        f"Фильмов с рейтингом >= 8.5: {high_rated_count} (их средняя длительность: {avg_runtime_top} мин)"
    ]


def save_answers(movies, output_path="results/answers.txt"):
    avg_rating = get_average_rating(movies)
    top_genre, top_count = get_top_genre(movies)
    count_2014 = count_by_year(movies, 2014)
    nolan_avg, tarantino_avg = compare_directors(
        movies, "Christopher Nolan", "Quentin Tarantino"
    )
    avg_ratio = get_avg_rating_per_minute(movies)

    lines = [
        f"Строк в файле: {len(movies)}",
        f"Средний рейтинг IMDb: {avg_rating}",
        f"Самый популярный жанр: {top_genre} ({top_count} фильмов)",
        f"Фильмов за 2014 год: {count_2014}",
        f"Средний рейтинг (Christopher Nolan vs Quentin Tarantino): {nolan_avg} против {tarantino_avg}",
        f"Средний рейтинг на минуту длительности (rating / runtime): {avg_ratio}",
        ""
    ] + get_numpy_stats(movies)

    text = "\n".join(lines)
    print(text)

    with open(output_path, mode="w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    movies_data = load_movies()
    save_answers(movies_data)
