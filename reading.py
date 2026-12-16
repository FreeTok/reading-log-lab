def read_pages(path):
    with open(path, encoding="utf-8") as file:
        return [int(line) for line in file if line.strip()]


def longest_streak(pages):
    best = 0
    current = 0
    for count in pages:
        if count > 0:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best


if __name__ == "__main__":
    pages = read_pages("pages.txt")
    print("Прочитано страниц:", sum(pages))
    print("Дней подряд без пропусков (рекорд):", longest_streak(pages))
