import os
import re
import argparse

def create_parser():
    parser = argparse.ArgumentParser(description="Добавление блоков для удобного копирования ссылок на заголовки.")
    parser.add_argument("path", type=str, help="Путь до директории с .md файлами.")
    return parser


def add_file_tag(lines, file_name):
    tag_line = f"#{file_name}\n"
    if lines and lines[0].strip() == tag_line.strip():
        return lines
    return [tag_line, "\n"] + lines


def process_md(file_path):
    file_name = os.path.splitext(os.path.basename(file_path))[0].replace(" ", "-")
    base_url = f"github.com/jmuriki/WorthGrid/wiki/{file_name}"

    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    lines = add_file_tag(lines, file_name)
    header_pattern = re.compile(r'^(#+)\s(.+)')
    processed_lines = []
    url_pattern = re.compile(r'^```url\n')

    for i, line in enumerate(lines):
        processed_lines.append(line)
        match = header_pattern.match(line)
        if match:
            header_text = match.group(2).lower().replace(".", "").replace(",", "").replace(" ", "-")
            url_block = f"```url\n{base_url}#{header_text}\n```\n"
            if i + 1 < len(lines) and url_pattern.match(lines[i + 1]):
                continue
            processed_lines.append(url_block)

    with open(file_path, 'w', encoding='utf-8') as file:
        file.writelines(processed_lines)


def get_md_paths(directory):
    md_paths = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".md"):
                md_path = os.path.join(root, file)
                md_paths.append(md_path)
    return md_paths


def main():
    parser = create_parser()
    args = parser.parse_args()
    md_paths = get_md_paths(args.path)

    for md_path in md_paths:
        process_md(md_path)


if __name__ == "__main__":
    main()
