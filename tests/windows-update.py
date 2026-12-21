"""Exercise the installed Windows helper in a temporary directory, without Steam."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check(installed, target):
    require(sys.platform == "win32", "Run on Windows")
    require(installed.name == "HLA-NoVR-Launcher-Helper.exe", "Wrong install name")
    with tempfile.TemporaryDirectory(prefix="NoVR update ") as root:
        base = Path(root)
        folder = base / "Steam Library"
        folder.mkdir()
        helper = folder / installed.name
        shutil.copyfile(installed, helper)
        app = folder / "HLA-NoVR-Launcher.exe"
        stage = app.with_name(app.name + ".update")
        marker = folder / "started.txt"
        other = base / app.name
        other.write_bytes(b"untouched")
        app.write_bytes(b"old")

        for case in ("missing", "empty"):
            if case == "empty":
                stage.touch()
            result = subprocess.run([helper, "update"], cwd=base, timeout=15)
            require(result.returncode == 1, f"{case} update accepted")
            require(app.read_bytes() == b"old", f"{case} update replaced launcher")
            require(not marker.exists(), f"{case} update started launcher")

        backup = folder / (app.name + ".rollback")
        stage.write_bytes(b"invalid executable")
        failed = subprocess.run([helper, "update"], cwd=base, timeout=15)
        require(failed.returncode == 1, "Invalid executable accepted")
        require(app.read_bytes() == b"old" and not backup.exists(), "Rollback failed")
        backup.write_bytes(b"preserve")
        shutil.copyfile(target, stage)
        stopped = subprocess.run([helper, "update"], cwd=base, timeout=15)
        require(stopped.returncode == 1 and not marker.exists(), "Pending recovery ignored")
        require(app.read_bytes() == b"old" and backup.read_bytes() == b"preserve", "Recovery overwritten")
        backup.unlink()
        shutil.copyfile(target, stage)
        # Keep the existing file open briefly, as when Godot is still exiting.
        with app.open("rb") as old:
            proc = subprocess.Popen([helper, "update"], cwd=base)
            try:
                time.sleep(0.5)
                require(proc.poll() is None, "Helper did not wait for launcher exit")
                require(old.read() == b"old", "Locked launcher was overwritten")
            finally:
                old.close()
                proc.wait(timeout=15)
        require(proc.returncode == 0, "Helper failed after launcher exit")
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if marker.exists() and marker.read_bytes() == b"updated":
                break
            time.sleep(0.05)
        else:
            raise RuntimeError("New launcher did not start beside the helper")
        require(not backup.exists(), "Backup left after successful launch")
        require(not stage.exists(), "Staging file left behind")
        require(app.read_bytes() == target.read_bytes(), "Launcher bytes differ")
        require(other.read_bytes() == b"untouched", "Wrong working directory")
        print("Windows helper passed: missing, empty, invalid, rollback, locked, replaced, relaunched")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True), Path(sys.argv[2]).resolve(strict=True))
