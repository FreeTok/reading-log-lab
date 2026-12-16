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


def goal_days(pages, goal):
    return sum(count >= goal for count in pages)


def summary(pages, goal=15):
    days = goal_days(pages, goal)
    return (
        f"Прочитано страниц: {sum(pages)}\n"
        f"Дней подряд без пропусков (рекорд): {longest_streak(pages)}\n"
        f"Цель от {goal} страниц: {days} из {len(pages)} дн."
    )


if __name__ == "__main__":
    pages = read_pages("pages.txt")
    print(summary(pages))
