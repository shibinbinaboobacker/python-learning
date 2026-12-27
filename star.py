rows = 3
i = 1

while i <= rows:
    spaces = " " * (2 *(rows-i))
    stars = "   ".join(["*"] * i)
    print(spaces+stars)
    i += 1
