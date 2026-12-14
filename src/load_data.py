import csv


def load_movies(filepath="data/source.csv"):
    movies = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            year_str = row["Released_Year"].strip()
            runtime_str = row["Runtime"].replace("min", "").strip()
            rating_str = row["IMDB_Rating"].strip()

            if not year_str.isdigit() or not runtime_str.isdigit():
                continue

            main_genre = row["Genre"].split(",")[0].strip()

            movies.append({
                "title": row["Series_Title"].strip(),
                "year": int(year_str),
                "runtime": int(runtime_str),
                "genre": main_genre,
                "rating": float(rating_str),
                "director": row["Director"].strip(),
                "votes": int(row["No_of_Votes"].strip())
            })
    return movies


if __name__ == "__main__":
    data = load_movies()
    print(f"Прочитано фильмов: {len(data)}")
    print("Первый фильм:", data[0])
