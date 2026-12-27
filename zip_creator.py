import zipfile
import pathlib

def make_archive(filepaths=[], filename="./compressed.zip"):
    with zipfile.ZipFile(filename, "w") as zip:
        for filepath in filepaths:
            filepath = pathlib.Path(filepath)
            zip.write(filepath, arcname=filepath.name)


if __name__ == "__main__":
    print("Cannot be executed directly")