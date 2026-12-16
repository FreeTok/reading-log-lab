def read_pages(path):
    with open(path, encoding="utf-8") as file:
        return [int(line) for line in file if line.strip()]


if __name__ == "__main__":
    pages = read_pages("pages.txt")
    print("Прочитано страниц:", sum(pages))
