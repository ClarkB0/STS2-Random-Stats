from pathlib import Path

directory = Path('Bailey Run Files')

for file_path in directory.iterdir():
    file_path.rename(file_path.with_suffix(".json"))
    print(file_path.name)