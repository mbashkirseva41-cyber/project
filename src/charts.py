import matplotlib.pyplot as plt
from load_data import load_movies


def plot_movies_by_year(movies):
    year_counts = {}
    for m in movies:
        y = m["year"]
        year_counts[y] = year_counts.get(y, 0) + 1

    years = sorted(year_counts.keys())
    counts = [year_counts[y] for y in years]

    plt.figure(figsize=(10, 5))
    plt.plot(years, counts, color="royalblue", linewidth=2)
    plt.title("Количество фильмов из топ-1000 по годам выхода")
    plt.xlabel("Год выхода")
    plt.ylabel("Количество фильмов")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("charts/1_movies_by_year.png", dpi=150)
    plt.close()


def plot_top_genres(movies):
    genre_counts = {}
    for m in movies:
        g = m["genre"]
        genre_counts[g] = genre_counts.get(g, 0) + 1

    top_genres = sorted(genre_counts.items(), key=lambda x: x[1], reverse=True)[:8]
    genres = [item[0] for item in top_genres]
    counts = [item[1] for item in top_genres]

    plt.figure(figsize=(10, 5))
    plt.bar(genres, counts, color="teal")
    plt.title("Топ-8 самых частых жанров в подборке")
    plt.xlabel("Основной жанр")
    plt.ylabel("Количество фильмов")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("charts/2_top_genres.png", dpi=150)
    plt.close()


def plot_rating_histogram(movies):
    ratings = [m["rating"] for m in movies]

    plt.figure(figsize=(9, 5))
    plt.hist(ratings, bins=15, color="coral", edgecolor="black")
    plt.title("Распределение рейтингов IMDb")
    plt.xlabel("Рейтинг IMDb")
    plt.ylabel("Частота (количество фильмов)")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("charts/3_rating_distribution.png", dpi=150)
    plt.close()


def plot_runtime_vs_rating(movies):
    runtimes = [m["runtime"] for m in movies]
    ratings = [m["rating"] for m in movies]

    plt.figure(figsize=(9, 5))
    plt.scatter(runtimes, ratings, alpha=0.5, color="purple")
    plt.title("Зависимость рейтинга IMDb от длительности фильма")
    plt.xlabel("Длительность (минуты)")
    plt.ylabel("Рейтинг IMDb")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("charts/4_runtime_vs_rating.png", dpi=150)
    plt.close()


def generate_all_charts(movies):
    plot_movies_by_year(movies)
    plot_top_genres(movies)
    plot_rating_histogram(movies)
    plot_runtime_vs_rating(movies)
    print("Все 4 графика успешно сохранены в папку charts/")


if __name__ == "__main__":
    data = load_movies()
    generate_all_charts(data)
