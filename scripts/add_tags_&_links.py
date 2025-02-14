import os
import re
import argparse


base_wiki_url = f"github.com/jmuriki/WorthGrid/wiki/"


def create_parser():
    parser = argparse.ArgumentParser(description="Добавление блоков для удобного копирования ссылок на заголовки.")
    parser.add_argument("path", type=str, help="Путь до директории с .md файлами.")
    return parser


def add_file_tag(base_lines, page_name):
    tag_line = f"#{page_name}\n"
    if base_lines and base_lines[0].strip() == tag_line.strip():
        return base_lines
    return [tag_line, "\n"] + base_lines


def process_md(file_path):
    new_lines = []

    with open(file_path, 'r', encoding='utf-8') as file:
        base_lines = file.readlines()

    page_name = os.path.splitext(os.path.basename(file_path))[0].replace(" ", "-")
    lines = add_file_tag(base_lines, page_name)
    page_url = f"{base_wiki_url}{page_name}"
    header_pattern = re.compile(r'^(#+)\s(.+)')
    url_pattern = re.compile(r'^```.*?\n(.*?)\n```$', re.DOTALL)

    num_lines = len(lines)
    line_num = 0
    while line_num < num_lines:
        line = lines[line_num]
        new_lines.append(line)
        match = header_pattern.match(line)
        if match:
            header_text = match.group(2).lower().replace(".", "").replace(",", "").replace(":", "").replace(" ", "-")
            header_url = f"```url\n{page_url}#{header_text}\n```\n"
            new_lines.append(header_url)

            next_line_num = line_num + 1

            while next_line_num < num_lines and lines[next_line_num].strip() == "":
                next_line_num += 1

            if next_line_num < num_lines and "```url" in lines[next_line_num]:
                next_line_num += 1
                while next_line_num < num_lines and "```" not in lines[next_line_num]:
                    next_line_num += 1
                line_num = next_line_num

        line_num += 1

    with open(file_path, 'w', encoding='utf-8') as file:
        file.writelines(new_lines)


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
