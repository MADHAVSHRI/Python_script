

import os
import csv

BASE_PATH = "C:\\testfiles"
OUTPUT_CSV = "dgsc_file_count_report.csv"


def count_files(folder_path):
    total_files = 0
    for root, dirs, files in os.walk(folder_path):
        total_files += len(files)
    return total_files


def main():
    report_data = []

    for folder in os.listdir(BASE_PATH):
        if folder.startswith("dgsc"):
            dgsc_path = os.path.join(BASE_PATH, folder)

            if os.path.isdir(dgsc_path):
                file_count = count_files(dgsc_path)
                report_data.append([folder, file_count])
                print(f"Counted: {folder} -> {file_count} files")

    # Write CSV
    csv_path = os.path.join(BASE_PATH, OUTPUT_CSV)
    with open(csv_path, mode="w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["FolderName", "TotalFileCount"])
        writer.writerows(report_data)

    print(f"\nCSV report generated at: {csv_path}")


if __name__ == "__main__":
    main()
