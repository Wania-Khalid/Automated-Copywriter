import csv

def save_results(results, filename="output.csv"):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "product_name",
            "platform",
            "tone",
            "generated_copy"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for row in results:
            writer.writerow(row)