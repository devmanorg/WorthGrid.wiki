import os
import re
import argparse


BASE_WIKI_URL = 'github.com/jmuriki/WorthGrid/wiki/'
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
WORTH_GRID_PATH = os.path.join(BASE_DIR, '..', 'ЦЕННОСТНАЯ СЕТКА')
INTERFACES_PATHS = ('DEV', 'DOC', 'INFRA', 'PROD')


def create_parser():
    parser = argparse.ArgumentParser(description='Скрипт для шаблонной правки файлы Ценностной Сетки.')
    parser.add_argument('-p', '--path', type=str, default=WORTH_GRID_PATH, help='Путь к директории с .md файлами.')
    return parser


# def get_md_paths(directory, limits=None):
#     md_paths = []
#     if limits == 'interfaces_paths':
#         interfaces_paths = ['DEV', 'DOC', 'INFRA', 'PROD']
#     for root, _, files in os.walk(directory):
#         for file in files:
#             if file.endswith('.md'):
#                 md_path = os.path.join(root, file)
#                 md_paths.append(md_path)
#     return md_paths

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


def delete_patterns(md_path):
    with open(md_path, "r", encoding="utf-8") as file:
        content = file.read()

    new_content = content

    # Удаление Coming soon
    pattern = re.compile(r'# \*\*Coming soon\.\.\.\*\*', re.IGNORECASE)
    match = pattern.search(content)
    if match:
        new_content = content[match.end():].lstrip()
        content = new_content

    # Удаление пустой строки
    pattern = re.compile(r'(?<=^\*{3}\n)[ \t]*\n(?=^```)', re.MULTILINE)
    match = pattern.search(content)
    if match:
        new_content = pattern.sub('', content)

    with open(md_path, "w", encoding="utf-8") as file:
        file.write(new_content)
        print(f'Обновленный файл сохранен.')


def add_interfaces_templates(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    insert_index = 1
    template = [
        '***\n',
        '```url\n',
        'github.com/jmuriki/WorthGrid/wiki/\n',
        '```\n',
        '# Интерфейс :\n',
        '- [ ] Вид интерфейса:...\n',
        '\n',
        '***\n',
        '```url\n',
        'github.com/jmuriki/WorthGrid/wiki/\n',
        '```\n',
        '# Пользователь Интерфейса хочет...\n',
        '- [ ] Тип пользователя:...\n',
    ]
    for line in template:
        lines.insert(insert_index, line)
        insert_index += 1

    with open(path, 'w', encoding='utf-8') as file:
        file.writelines(lines)


def get_page_name(md_path):
    basename = os.path.basename(md_path)
    name, _ = os.path.splitext(basename)
    page_name = name.replace(' ', '-')
    return page_name


def add_file_tag(base_lines, page_name):
    tag_line = f'#{page_name}\n'
    if base_lines and base_lines[0].strip() == tag_line.strip():
        return base_lines
    return [tag_line, '\n'] + base_lines


def get_lines(md_path, page_name):
    with open(md_path, 'r', encoding='utf-8') as file:
        base_lines = file.readlines()
    lines_with_tag = add_file_tag(base_lines, page_name)
    return lines_with_tag


def process_md(lines, md_path, page_name):
    new_lines = []
    page_url = f'{BASE_WIKI_URL}{page_name}'
    header_pattern = re.compile(r'^(#+)\s(.+)')
    url_pattern = re.compile(r'^```url')
    num_lines = len(lines)
    line_num = 0
    while line_num < num_lines:
        line = lines[line_num]
        url_match = url_pattern.match(line)
        if url_match:
            line_num += 3
        else:
            new_lines.append(line)
            header_match = header_pattern.match(line)
            if header_match:
                header_text = header_match.group(2).lower().replace('.', '').replace(',', '').replace(':', '').replace(' ', '-')
                header_url = f'```url\n{page_url}#{header_text}\n```\n'
                last_index = len(new_lines) - 1
                new_lines.insert(last_index, header_url)

                next_line_num = line_num + 1

                while next_line_num < num_lines and lines[next_line_num].strip() == '':
                    next_line_num += 1

                if next_line_num < num_lines and '```url' in lines[next_line_num]:
                    next_line_num += 1
                    while next_line_num < num_lines and '```' not in lines[next_line_num]:
                        next_line_num += 1
                    line_num = next_line_num

            line_num += 1

    with open(md_path, 'w', encoding='utf-8') as file:
        file.writelines(new_lines)


def main():
    parser = create_parser()
    args = parser.parse_args()

    interfaces_paths = get_md_paths(args.path, 'INTERFACES_PATHS')
    for path in interfaces_paths:
        add_interfaces_templates(path)

    md_paths = get_md_paths(args.path)
    for md_path in md_paths:
        delete_patterns(md_path)
        page_name = get_page_name(md_path)
        lines = get_lines(md_path, page_name)
        process_md(lines, md_path, page_name)


if __name__ == '__main__':
    main()
