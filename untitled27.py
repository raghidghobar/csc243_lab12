def main():
    records = []

    try:
        with open("scores.txt") as file:
            for line in file:
                fields = line.strip().split(",")

                name = fields[0]

                try:
                    score = int(fields[1])
                    records.append([name, score])
                except ValueError:
                    continue

        for record in records:
            if record[0] == "Karim":
                print(record[1])

        print(len(records))

    except FileNotFoundError:
        print("File not found.")


main()