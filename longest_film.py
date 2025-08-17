def longest_film(film_1: str, film_2: str, film_3: str) -> str:
    list_films = [film_1, film_2, film_3]
    return max(list_films, key=len)