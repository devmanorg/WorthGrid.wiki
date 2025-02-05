#!/usr/bin/env python3

import os
import re
from datetime import datetime


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
ELEMENTS = ["Вид интерфейса", "Тип пользователя", "Ключевая функция", "Типичная история"]


def find_md_files():
    md_files = []
    for dirpath, _, filenames in os.walk(BASE_DIR):
        for filename in filenames:
            if filename.endswith(".md"):
                md_files.append(os.path.join(dirpath, filename))
    return md_files

def find_and_replace_marked_lines(md_files):
    summary = []

    for md_path in md_files:
        with open(md_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        new_lines = []
        marked_lines = []
        for i, line in enumerate(lines):
            if line.startswith("- [x]".strip()) and any(keyword in line for keyword in ELEMENTS):
                marked_lines.append(f"\n{line.strip()}")
                new_lines.append(re.sub(r"- \[x\]", "- [ ]", line))
            else:
                new_lines.append(line)

        with open(md_path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

        if marked_lines:
            summary.append(f"# {os.path.basename(md_path)}\n")
            summary.extend(marked_lines)

    return summary

def create_report(summary):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_file = os.path.join(BASE_DIR, f"report_{timestamp}.md")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Выполненные задачи\n\n")
        if summary:
            f.writelines(line + "\n" for line in summary)
        else:
            f.write("Ценностная сетка была проверена полностью.\n")

    print(f"Обнаружено {len(summary)} выполненных задач. Итог сохранён в {output_file}")

def main():
    md_files = find_md_files()
    summary = find_and_replace_marked_lines(md_files)
    create_report(summary)

if __name__ == "__main__":
    main()
