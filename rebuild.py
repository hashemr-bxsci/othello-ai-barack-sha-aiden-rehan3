from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
subprocess.run([sys.executable, "-m", "pygbag", "--build", "Othello"], cwd=root, check=True)
for file in (root / "Othello/build/web").iterdir():
    if file.is_file():
        shutil.copy2(file, root / file.name)
