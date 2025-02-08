#!/usr/bin/env python3

import os
import re
import sys

from datetime import datetime


if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

INTERFACE = "Вид интерфейса"
USER = "Тип пользователя"
FUNCTION = "Ключевая функция"
CASE = "Типичная история"
ELEMENTS = [INTERFACE, USER, FUNCTION, CASE]


def find_md_files():
    md_filepaths = []
    for dirpath, _, filenames in os.walk(BASE_DIR):
        for filename in filenames:
            if filename.endswith(".md"):
                md_filepaths.append(os.path.join(dirpath, filename))
    return md_filepaths


def find_marked_lines(md_filepaths):
    summary = []

    for md_path in md_filepaths:
        with open(md_path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        new_lines = []
        marked_lines = []
        for i, line in enumerate(lines):
            if line.startswith("- [x]".strip()) and any(keyword in line for keyword in ELEMENTS):
                marked_lines.append(f"\n{line.strip()}")
                new_lines.append(re.sub(r"- \[x\]", "- [ ]", line))
            else:
                new_lines.append(line)

        with open(md_path, "w", encoding="utf-8") as file:
            file.writelines(new_lines)

        if marked_lines:
            summary.append(f"# {os.path.basename(md_path)}\n")
            summary.extend(marked_lines)

    return summary


def create_report(summary):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_file_path = os.path.join(BASE_DIR, f"report_{timestamp}.md")

    with open(report_file_path, "w", encoding="utf-8") as file:
        file.write("# Отмеченные элементы\n\n")
        if summary:
            file.writelines(line + "\n" for line in summary)
        else:
            file.write("Ценностная сетка была просмотрена полностью.\n")

    print(f"Обнаружено {len(summary)} отмеченных элементов ЦС. Итог сохранён в {report_file_path}")


def main():
    md_filepaths = find_md_files()
    summary = find_marked_lines(md_filepaths)
    create_report(summary)


if __name__ == "__main__":
    main()
