from prompt_builder import build_prompt
from llm_client import generate_text
from config import TEMPERATURE, TOP_P
from csv_loader import load_csv
from validator import validate_row
from csv_writer import save_results

from retry_client import safe_generate
from logger import log_info, log_error

import argparse


def main():

    print("\n=== AI MARKETING COPY GENERATOR ===\n")

    # ---------------- CLI ARGUMENTS ----------------
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--mode",
        choices=["single", "csv"],
        required=True
    )

    parser.add_argument(
        "--file",
        help="Path to CSV file (required if mode=csv)"
    )

    args = parser.parse_args()

    # ---------------- SINGLE MODE ----------------
    if args.mode == "single":

        product_name = input("Enter product name: ").strip()
        platform = input("Enter platform: ").strip()
        tone = input("Enter tone: ").strip()

        if not product_name or not platform:
            print("Invalid input")
            return

        log_info("Single mode started")

        prompt = build_prompt(product_name, platform, tone)

        try:
            response = safe_generate(prompt, TEMPERATURE, TOP_P)
            print("\n--- RESULT ---\n")
            print(response)

            log_info(f"Generated single output for {product_name}")

        except Exception as e:
            log_error(f"Single mode failed: {str(e)}")
            print("Error generating response")

    # ---------------- CSV MODE ----------------
    elif args.mode == "csv":

        file_path = args.file

        if not file_path:
            print("Please provide CSV file using --file")
            return

        log_info(f"CSV mode started with file: {file_path}")

        rows = load_csv(file_path)
        results = []

        for row in rows:

            try:

                # -------- VALIDATION --------
                if not validate_row(row):
                    log_info(f"Skipping invalid row: {row}")
                    continue

                # -------- PROMPT BUILD --------
                prompt = build_prompt(
                    row["product_name"],
                    row["platform"],
                    row["tone"]
                )

                # -------- LLM CALL (RETRY SAFE) --------
                response = safe_generate(prompt, TEMPERATURE, TOP_P)

                print("\n--- RESULT ---")
                print(row["product_name"])
                print(response)

                # -------- STORE RESULT --------
                results.append({
                    "product_name": row["product_name"],
                    "platform": row["platform"],
                    "tone": row["tone"],
                    "generated_copy": response
                })

                log_info(f"Processed: {row['product_name']}")

            except Exception as e:
                log_error(f"Failed row {row}: {str(e)}")
                print(f"Error processing {row.get('product_name', 'unknown')}")

        # -------- SAVE OUTPUT --------
        save_results(results)

        print("\nResults saved to output.csv")
        log_info("CSV processing completed")

    else:
        print("Invalid mode")


if __name__ == "__main__":
    main()