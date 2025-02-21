#!/usr/bin/env python3

import os
import re
import argparse


WIKI_BASE_URLBASE_URL = 'github.com/jmuriki/WorthGrid/wiki/'
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
WORTH_GRID_PATH = os.path.join(BASE_DIR, '..', 'ЦЕННОСТНАЯ СЕТКА')
INTERFACES_PATHS = ('DEV', 'DOC', 'INFRA', 'PROD')


def create_parser():
    parser = argparse.ArgumentParser(description='Скрипт для шаблонной правки файлов Ценностной Сетки.')
    parser.add_argument('-i', '--interfaces', action='store_true', help='Только Интерфейсы.')
    parser.add_argument('-p', '--path', type=str, default=WORTH_GRID_PATH, help='Путь к директории с .md файлами.')
    return parser


def get_md_paths(directory, limits=None):
    md_paths = []

    for root, _, files in os.walk(directory):
        if limits:
            path_parts = root.split(os.sep)
            if not any(name in path_parts for name in globals()[limits]):
                continue

        for file in files:
            if file.endswith('.md'):
                md_path = os.path.join(root, file)
                md_paths.append(md_path)

    return md_paths


def add_interfaces_templates(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()
    with open(path, 'w', encoding='utf-8') as file:
        file.writelines(lines)


def remove_text_by_patterns(md_path):
    with open(md_path, "r", encoding="utf-8") as file:
        content = file.read()

    new_content = content

    # Удаление всего до Coming soon... включительно
    pattern = re.compile(r'# \*\*Coming soon\.\.\.\*\*', re.IGNORECASE)
    match = pattern.search(content)
    if match:
        new_content = content[match.end():].lstrip()
        content = new_content

    # Удаление пустой строки между *** и ```
    pattern = re.compile(r'(?<=^\*{3}\n)[ \t]*\n(?=^```)', re.MULTILINE)
    match = pattern.search(content)
    if match:
        new_content = pattern.sub('', content)

    with open(md_path, "w", encoding="utf-8") as file:
        file.write(new_content)
        print(f'Обновленный файл сохранен.')


def get_page_name(md_path):
    basename = os.path.basename(md_path)
    name, _ = os.path.splitext(basename)
    page_name = name.replace(' ', '-')
    return page_name


def add_file_tag(base_lines, page_name):
    tag_line = f'#{page_name}\n'
    if base_lines and base_lines[0].strip() == tag_line.strip():
        return base_lines

    pattern = re.compile(r'\*\*\*')
    for index, line in enumerate(base_lines):
        match = pattern.search(line)
        if match:
            return [tag_line, '\n'] + base_lines[index:]


def get_lines(md_path, page_name):
    with open(md_path, 'r', encoding='utf-8') as file:
        base_lines = file.readlines()
    lines_with_tag = add_file_tag(base_lines, page_name)
    return lines_with_tag


def get_header_url(header_match, page_name):
    header_text = header_match.group(2)
    header_text = header_text.lower().replace(' ', '-')
    header_text = re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', header_text)
    symbols_to_remove = '.,:!?\'"()'
    for symbol in symbols_to_remove:
        header_text = header_text.replace(symbol, '')

    page_url = f'{WIKI_BASE_URLBASE_URL}{page_name}'
    header_url = f'```url\n{page_url}#{header_text}\n```\n'
    return header_url


def renew_check_boxes(lines):
    new_lines = []
    for line in lines:
        if 'Анти-паттерн' in line:
            pass
        new_lines.append(line)
    return new_lines


def renew_links(lines, md_path, page_name):
    new_lines = []

    url_pattern = re.compile(r'^```url')
    header_pattern = re.compile(r'^(#+)\s(.+)')

    total_lines = len(lines)
    next_line_num = 0
    while next_line_num < total_lines:
        line = lines[next_line_num]

        url_match = url_pattern.match(line)
        if url_match:
            next_line_num += 3
            continue

        new_lines.append(line)

        header_match = header_pattern.match(line)
        if header_match:
            header_url = get_header_url(header_match, page_name)
            new_lines.insert(len(new_lines) - 1, header_url)

        next_line_num += 1

    return new_lines


def main():
    parser = create_parser()
    args = parser.parse_args()

    only_interfaces = args.interfaces
    if only_interfaces:
        interfaces_paths = get_md_paths(args.path, 'INTERFACES_PATHS')
        for path in interfaces_paths:
            add_interfaces_templates(path)

    md_paths = get_md_paths(args.path)
    for md_path in md_paths:
        remove_text_by_patterns(md_path)
        page_name = get_page_name(md_path)
        lines = get_lines(md_path, page_name)
        if lines:
            # lines = renew_check_boxes(lines)
            lines = renew_links(lines, md_path, page_name)
            with open(md_path, 'w', encoding='utf-8') as file:
                file.writelines(lines)


if __name__ == '__main__':
    main()
