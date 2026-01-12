import os
import shutil
import csv
from collections import defaultdict

BASE_PATH = "C:\\testfiles"
TARGET_BASE = "C:\\dgsc_grouped_files"

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".pdf", ".png", ".gif", ".bmp", ".webp")

duplicate_logs = []

def copy_documents_folder(source_documents, target_documents):
   if not os.path.exists(target_documents):
       shutil.copytree(source_documents, target_documents)
       print(f"Copied folder: {source_documents} -> {target_documents}")
   else:
       print(f"Documents already exists, skipped: {target_documents}")

def copy_files_flat(source_documents, target_dgsc_folder, root_folder):
   for root, dirs, files in os.walk(source_documents):
       for file in files:
           if file.lower().endswith(IMAGE_EXTENSIONS):
               src_path = os.path.join(root, file)
               dest_path = os.path.join(target_dgsc_folder, file)

               if os.path.exists(dest_path):
                   duplicate_logs.append([root_folder, file, src_path])

                   name, ext = os.path.splitext(file)
                   counter = 1
                   while os.path.exists(dest_path):
                       dest_path = os.path.join(
                           target_dgsc_folder, f"{name}_{counter}{ext}"
                       )
                       counter += 1

               shutil.copy2(src_path, dest_path)
               print(f"Copied file: {src_path} -> {dest_path}")


def copy_root_level_files(dgsc_source_folder, target_dgsc_folder, root_folder):
   for item in os.listdir(dgsc_source_folder):
       src_path = os.path.join(dgsc_source_folder, item)

       if os.path.isfile(src_path) and item.lower().endswith(IMAGE_EXTENSIONS):
           dest_path = os.path.join(target_dgsc_folder, item)

           if os.path.exists(dest_path):
               duplicate_logs.append([root_folder, item, src_path])

               name, ext = os.path.splitext(item)
               counter = 1
               while os.path.exists(dest_path):
                   dest_path = os.path.join(
                       target_dgsc_folder, f"{name}_{counter}{ext}"
                   )
                   counter += 1

           shutil.copy2(src_path, dest_path)
           print(f"Copied root file: {src_path} -> {dest_path}")



def write_duplicate_log():
   if not duplicate_logs:
       return

   log_file_path = os.path.join(TARGET_BASE, "duplicate_file_log.csv")

   grouped_logs = defaultdict(list)
   for root_folder, file_name, location in duplicate_logs:
       grouped_logs[root_folder].append([file_name, location])

   with open(log_file_path, mode="w", newline="") as file:
       writer = csv.writer(file)
       writer.writerow(["RootFolder", "FileName", "OriginalLocation"])

       for root_folder, records in grouped_logs.items():
           first_row = True
           for file_name, location in records:
               if first_row:
                   writer.writerow([root_folder, file_name, location])
                   first_row = False
               else:
                   writer.writerow(["", file_name, location])

           writer.writerow([])
           writer.writerow([])

   print(f"\nDuplicate file log created at: {log_file_path}")


def main():
   os.makedirs(TARGET_BASE, exist_ok=True)

   for folder in os.listdir(BASE_PATH):
       if folder.startswith("dgsc"):
           dgsc_source = os.path.join(BASE_PATH, folder)
           documents_path = os.path.join(dgsc_source, "Documents")

           if not os.path.isdir(documents_path):
               continue

           target_dgsc_folder = os.path.join(TARGET_BASE, folder)
           os.makedirs(target_dgsc_folder, exist_ok=True)

           target_documents_folder = os.path.join(target_dgsc_folder, "Documents")

           print(f"\nProcessing: {documents_path}")
           copy_root_level_files(dgsc_source, target_dgsc_folder, folder)
           copy_documents_folder(documents_path, target_documents_folder)
           copy_files_flat(documents_path, target_dgsc_folder, folder)
   write_duplicate_log()

if __name__ == "__main__":
   main()
