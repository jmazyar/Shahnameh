"""script.py — prints the sentences of a story with their numbers, for writing its film:  python3 script.py zal"""
import sys
from stage import Film

for id in sys.argv[1:]:
    film = Film(id)
    print(f"## {id}: {film.length:.0f} s")
    for p, said in enumerate(film.text):
        a, b = film.paragraphs[p]
        print(f"paragraph {p} ({b - a:.0f} s)")
        for i, s in enumerate(said):
            print(f"  {i}  {s}")
