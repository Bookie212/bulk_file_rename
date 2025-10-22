import os

def bulk_file_rename(source):
  counts = {"pics": 1, "music": 1, "pdf": 1, "text": 1, "file": 1}

  # iteration over the source folder
  for file in os.listdir(source):
      # Joins folder & filesname into one path
      source_path = os.path.join(source, file)

      # Skips subfolders
      if os.path.isdir(source_path):
          continue

      # Gets the extension on the files
      file_base, file_ext = os.path.splitext(file)

      file_ext_lower  = file_ext.lower()

      # Naming the files prefixs
      prefix = "file"
      if file_ext_lower in (".jpg", ".jpeg", ".png"):
          prefix = "pics"
      elif file_ext_lower in (".docx", ".txt"):
          prefix = "text"
      elif file_ext_lower == ".mp3":
          prefix = "music"
      elif file_ext_lower == ".pdf":
          prefix = "pdf"

      # If file is already renamed skips it
      if file_base.startswith(f"{prefix}_"):
          print(f"Already renamed {file}...... Skipping")
          continue

      # Gets current count of this prefix
      current_count = counts[prefix]

      new_name = f"{prefix}_{current_count}{file_ext}"
      new_path = os.path.join(source, new_name)

      try:
        os.rename(source_path, new_path)
        counts[prefix] += 1
      except FileExistsError:
          counts[prefix] += 1
          print(f"Renamed failed: {new_name} already exists.... Trying next number")
      except Exception as e:
        print(f"Renamed failed for: {e}")
        continue

  print("Files rename successful")


bulk_file_rename(r"C:\Users\user\Desktop\sample folder")