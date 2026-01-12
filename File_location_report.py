import os
import csv
import re
from collections import defaultdict

BASE_PATH = "/home/cdac/Videos/DB (2)/testfiles"
OUTPUT_CSV = "dgsc_file_location_report.csv"

def natural_sort_key(path):
   return [
       int(text) if text.isdigit() else text.lower()
       for text in re.split(r'(\d+)', path)
   ]

def collect_files(folder_path):
   records = []
   for root, dirs, files in os.walk(folder_path):
       for file in files:
           full_path = os.path.join(root, file)
           records.append((file, full_path))
   return records


def main():
   grouped_data = defaultdict(list)

   for folder in os.listdir(BASE_PATH):
       if folder.startswith("dgsc"):
           dgsc_path = os.path.join(BASE_PATH, folder)

           if os.path.isdir(dgsc_path):
               files_data = collect_files(dgsc_path)
               grouped_data[folder].extend(files_data)
               print(f"Collected: {folder} -> {len(files_data)} files")

   csv_path = os.path.join(BASE_PATH, OUTPUT_CSV)

   with open(csv_path, mode="w", newline="") as csvfile:
       writer = csv.writer(csvfile)
       writer.writerow(["RootFolder", "TotalFileCount", "FileName", "OriginalFilePath"])

       for root_folder, records in grouped_data.items():

           records.sort(key=lambda x: natural_sort_key(x[1]))

           total_count = len(records)

           first_row = True
           for file_name, file_path in records:
               if first_row:
                   writer.writerow([root_folder, total_count, file_name, file_path])
                   first_row = False
               else:
                   writer.writerow(["", "", file_name, file_path])

           writer.writerow([])
           writer.writerow([])

   print(f"\nCSV inventory report generated at:\n{csv_path}")


if __name__ == "__main__":
   main()