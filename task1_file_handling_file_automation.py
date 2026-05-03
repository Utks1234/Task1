import os
import shutil

source_file = "sample.txt"
renamed_file = "renamed_sample.txt"
folder_name = "test_folder"

try:
    with open(source_file, "w") as file:
        file.write("Hello, this is a sample file.\n")
        file.write("Python file handling automation.\n")

    print("File created.")

    with open(source_file, "r") as file:
        print("\nContent:\n", file.read())

    os.rename(source_file, renamed_file)

    os.makedirs(folder_name, exist_ok=True)
    shutil.move(renamed_file, f"{folder_name}/{renamed_file}")

    os.remove(f"{folder_name}/{renamed_file}")

    print("Automation completed successfully.")

except Exception as e:
    print("Error:", e)
