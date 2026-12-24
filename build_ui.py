"""Biên dịch giao diện Qt Designer bằng pyside6-uic."""
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

UI = Path(__file__).resolve().parent / "ui"


def main():
    output = UI / "generated"
    output.mkdir(exist_ok=True)
    imports = []
    classes = []
    entries = []
    for source in sorted((UI / "forms").glob("*.ui")):
        name = source.stem
        module = "ui_" + name
        target = output / (module + ".py")
        subprocess.run(
            [sys.executable, "-c", "from PySide6.scripts.pyside_tool import uic; uic()",
             str(source), "-o", str(target)], check=True
        )
        root = ElementTree.parse(source).getroot()
        form = root.findtext("class")
        base = root.find("widget").get("class")
        imports.append(f"from .{module} import Ui_{form}")
        classes.append(f"class {form}(QtWidgets.{base}, Ui_{form}):\n    pass")
        entries.append(f'    "{name}": {form},')
        print(f"{source.name} -> {target.name}")

    registry = [
        "# Sinh tự động bởi build_ui.py. Không sửa trực tiếp.",
        "from PySide6 import QtWidgets", *imports, "", "",
        "\n\n\n".join(classes), "", "", "FORMS = {", *entries, "}", "",
    ]
    (output / "__init__.py").write_text("\n".join(registry), encoding="utf-8")


if __name__ == "__main__":
    main()
