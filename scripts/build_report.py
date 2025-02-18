#!/usr/bin/env python3

import os
import re
import sys
import time
import argparse
import subprocess

from pprint import pprint
from datetime import datetime


BASE_DIR = os.path.abspath(os.path.dirname(__file__))

INTERFACE = 'Вид интерфейса'
USER = 'Тип пользователя'
FUNCTION = 'Ключевая функция'
CASE = 'Типичная история'
ANTI_PATTERN = 'Анти-паттерн'
ELEMENTS = [INTERFACE, USER, FUNCTION, CASE, ANTI_PATTERN]


def create_parser():
    parser = argparse.ArgumentParser(description="Скрипт для работы с репозиторием ЦС и создания отчётов.")
    parser.add_argument('-c', '--clear', action='store_true', help='Обнулить чек-боксы.')
    parser.add_argument('-d', '--detailed', action='store_true', help='Детальный отчёт.')
    parser.add_argument('-n', '--name', type=str, default='ЦС_отчёт', help='Задать название отчёта.')
    parser.add_argument('-p', '--preview', action='store_true', help='Только превью.')
    parser.add_argument('-u', '--update', action='store_true', help='Обновить репозиторий.')
    return parser


def check_updates(is_update=False, remote='origin', branch='master'):
    try:
        subprocess.run(['git', 'fetch', remote], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        local_commit = subprocess.check_output(['git', 'rev-parse', branch]).strip().decode('utf-8')
        remote_commit = subprocess.check_output(['git', 'rev-parse', f'{remote}/{branch}']).strip().decode('utf-8')

        if local_commit != remote_commit:
            print('Доступна свежая версия Ценностной Сетки. Запустите скрипт с флагом "-u".')
        else:
            print('У вас установлена свежая версия Ценностной Сетки.')

    except subprocess.CalledProcessError:
        raise "Ошибка: Проверьте, что репозиторий корректен и Git установлен."


def find_md_files():
    md_filepaths = []
    worth_grid_path = os.path.join(BASE_DIR, '..', 'ЦЕННОСТНАЯ СЕТКА')
    for dirpath, _, filenames in os.walk(worth_grid_path):
        for filename in filenames:
            if filename.endswith('.md'):
                md_filepaths.append(os.path.join(dirpath, filename))
    return md_filepaths


def get_interface_name(md_path):
    basename = os.path.basename(md_path)
    name, _ = os.path.splitext(basename)
    return name


def get_report_lines(md_filepaths, is_detailed):
    report_lines = []

    for md_path in md_filepaths:
        with open(md_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        new_lines = []
        marked_lines = []

        for index, line in enumerate(lines):

            if CASE in line:
                case_line = line
                case_line_index = index
            elif FUNCTION in line:
                case_line = ''
                case_line_index = None
                function_line = line
                function_line_index = index
            elif USER in line:
                case_line = ''
                case_line_index = None
                function_line = ''
                function_line_index = None
                user_line = line
                user_line_index = index
            elif INTERFACE in line:
                case_line = ''
                case_line_index = None
                function_line = ''
                function_line_index = None
                user_line = ''
                user_line_index = None
                interface_line = line
                interface_line_index = index

            if line.startswith('- [x]'.strip()):

                if interface_line and '- [x]' not in interface_line:
                    checked_interface_line = interface_line.replace('- [ ]', '- [x]')
                    marked_lines.append(f'\n{checked_interface_line.strip()}')
                    new_lines[interface_line_index] = checked_interface_line
                    interface_line = None
                    interface_line_index = None

                if user_line and '- [x]' not in user_line:
                    checked_user_line = user_line.replace('- [ ]', '- [x]')
                    marked_lines.append(f'\n{checked_user_line.strip()}')
                    new_lines[user_line_index] = checked_user_line
                    user_line = ''
                    user_line_index = None

                if function_line and '- [x]' not in function_line:
                    checked_function_line = function_line.replace('- [ ]', '- [x]')
                    marked_lines.append(f'\n{checked_function_line.strip()}')
                    new_lines[function_line_index] = checked_function_line
                    function_line = ''
                    function_line_index = None

                if case_line and '- [x]' not in case_line:
                    checked_case_line = case_line.replace('- [ ]', '- [x]')
                    marked_lines.append(f'\n{checked_case_line.strip()}')
                    new_lines[case_line_index] = checked_case_line
                    case_line = ''
                    case_line_index = None

                if is_detailed:
                    marked_lines.append(f'{line.strip()}')
                elif any(keyword in line for keyword in ELEMENTS):
                    marked_lines.append(f'{line.strip()}')

            new_lines.append(line)

        with open(md_path, 'w', encoding='utf-8') as file:
            file.writelines(new_lines)

        if marked_lines:
            marked_lines.insert(0, f'# {get_interface_name(md_path)}')
            if report_lines:
                report_lines.extend('\n')
            report_lines.extend(marked_lines)

    return report_lines


def refine_report_lines(report_lines):
    if report_lines:
        for index, line in enumerate(report_lines):
            if INTERFACE in line:
                report_lines[index] = f"{line}"#.replace('- [x] ', '')
            if USER in line:
                report_lines[index] = f"    {line}"#.replace('- [x] ', '')
            elif FUNCTION in line:
                report_lines[index] = f"        {line}"#.replace('- [x] ', '')
            elif CASE in line:
                report_lines[index] = f"            {line}"#.replace('- [x] ', '')
            elif not INTERFACE in line and '- [x]' in line:
                report_lines[index] = f"                {line}"
    return report_lines


def create_report(marked_lines, name):
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')

    reports_directory = os.path.join(BASE_DIR, '..', 'reports')
    os.makedirs(reports_directory, exist_ok=True)

    report_file_path = os.path.join(reports_directory, f'{timestamp}_{name}.md')

    with open(report_file_path, 'w', encoding='utf-8') as file:
        file.writelines(line + '\n' for line in marked_lines)

    return report_file_path


def clear_check_boxes(md_filepaths):
    for md_path in md_filepaths:
        with open(md_path, 'r+', encoding='utf-8') as file:
            content = file.read().replace('- [x]', '- [ ]')
            file.seek(0)
            file.write(content)
            file.truncate()


def main():
    parser = create_parser()
    args = parser.parse_args()

    is_clear = args.clear
    is_detailed = args.detailed
    report_name = args.name
    is_preview = args.preview
    is_update = args.update

    check_updates(is_update)

    md_filepaths = find_md_files()
    report_lines = get_report_lines(md_filepaths, is_detailed)
    refined_lines = refine_report_lines(report_lines)

    if refined_lines and is_preview:
        print('\n'.join(refined_lines))
    elif refined_lines:
        report_file_path = create_report(refined_lines, report_name)
        print(f'Обнаружено {len(refined_lines)} задействованных элементов ЦС.')
        print('Отчёт успешно сформирован.')
        print('Полный путь к отчёту:')
        print(f'"{report_file_path}"')
    else:
        print('Все чек-боксы пусты. Формирование отчёта приостановлено.')

    if is_clear and refined_lines:
        clear_check_boxes(md_filepaths)
        print('Чек-боксы успешно сброшены.')

if __name__ == '__main__':
    main()
