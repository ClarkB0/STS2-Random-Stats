from pathlib import Path

file_path = 'Bailey Run Files'
directory = Path(file_path)

for file_path in directory.glob('*.backup'):
    file_path.unlink()
    print(f'Deleted {file_path.name}')