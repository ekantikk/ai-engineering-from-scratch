#!/usr/bin/env python3
from __future__ import annotations

import os
from pathlib import Path
import re
import sys
from typing import List, Optional

ROOT = Path(__file__).resolve().parent.parent

SECTION_HEADING_RE = re.compile(r'^(#{1,3})\s+(.*)')


def list_phase_dirs(root: Path) -> List[Path]:
    phases = sorted(
        [p for p in (root / 'phases').iterdir() if p.is_dir() and p.name[:2].isdigit()],
        key=lambda p: p.name,
    )
    return phases


def list_lesson_dirs(phase_dir: Path) -> List[Path]:
    lessons = sorted(
        [p for p in phase_dir.iterdir() if p.is_dir() and p.name[:2].isdigit()],
        key=lambda p: p.name,
    )
    return lessons


def read_lesson_file(lesson_dir: Path) -> str:
    doc_path = lesson_dir / 'docs' / 'en.md'
    if not doc_path.exists():
        raise FileNotFoundError(f'Lesson document not found: {doc_path}')
    return doc_path.read_text(encoding='utf-8')


def split_into_sections(text: str) -> List[dict[str, str]]:
    lines = text.splitlines()
    sections: List[dict[str, str]] = []
    current: Optional[dict[str, str]] = None

    for line in lines:
        match = SECTION_HEADING_RE.match(line)
        if match:
            if current is not None:
                sections.append(current)
            level = len(match.group(1))
            title = match.group(2).strip()
            current = {
                'heading': title,
                'level': level,
                'content': '',
            }
            continue
        if current is None:
            current = {'heading': 'Introduction', 'level': 1, 'content': ''}
        current['content'] += line + '\n'

    if current is not None:
        sections.append(current)
    return sections


def format_section(section: dict[str, str], index: int, total: int) -> str:
    heading = section['heading']
    level = section['level']
    marker = '=' if level <= 2 else '-'
    header = f"{heading}\n{marker * len(heading)}\n"
    content = section['content'].rstrip('\n')
    stats = f"\n[{index+1}/{total}] commands: Enter=next, b=back, s=toc, q=quit\n"
    return f"{header}\n{content}\n{stats}"


def choose_phase(phases: List[Path]) -> Path:
    print('Select a phase:')
    for idx, phase in enumerate(phases, start=1):
        print(f'  {idx}. {phase.name}')
    while True:
        choice = input('Phase number: ').strip()
        if choice.isdigit() and 1 <= int(choice) <= len(phases):
            return phases[int(choice) - 1]
        print('Please enter a valid phase number.')


def choose_lesson(lessons: List[Path]) -> Path:
    print('\nSelect a lesson:')
    for idx, lesson in enumerate(lessons, start=1):
        print(f'  {idx}. {lesson.name}')
    while True:
        choice = input('Lesson number: ').strip()
        if choice.isdigit() and 1 <= int(choice) <= len(lessons):
            return lessons[int(choice) - 1]
        print('Please enter a valid lesson number.')


def show_toc(sections: List[dict[str, str]]) -> None:
    print('\nTable of contents:')
    for idx, section in enumerate(sections, start=1):
        indent = '  ' * (section['level'] - 1)
        print(f'{idx}. {indent}{section["heading"]}')
    print()


def run_interactive_reader(lesson_dir: Path) -> None:
    markdown = read_lesson_file(lesson_dir)
    sections = split_into_sections(markdown)
    current = 0
    total = len(sections)

    print(f'\nReading lesson: {lesson_dir.name}')
    print(f'Path: {lesson_dir}\n')
    show_toc(sections)

    while True:
        print(format_section(sections[current], current, total))
        command = input('Command (enter/b/q/s/n/p): ').strip().lower()
        if command == 'q':
            print('Goodbye!')
            return
        if command == 'b' or command == 'p':
            if current > 0:
                current -= 1
            else:
                print('Already at the first section.')
            continue
        if command == 's':
            show_toc(sections)
            continue
        if command == 'n':
            if current < total - 1:
                current += 1
            else:
                print('Already at the last section.')
            continue
        if command.isdigit():
            idx = int(command) - 1
            if 0 <= idx < total:
                current = idx
            else:
                print('Invalid section number.')
            continue
        if command == '':
            if current < total - 1:
                current += 1
            else:
                print('Already at the last section.')
            continue
        print('Unknown command. Use enter, b, p, s, n, q, or section number.')


def choose_lesson_path(arg: Optional[str] = None) -> Path:
    if arg:
        path = Path(arg)
        if path.is_dir() and (path / 'docs' / 'en.md').exists():
            return path
        raise SystemExit(f'Lesson path not found: {path}')
    phases = list_phase_dirs(ROOT)
    phase = choose_phase(phases)
    lessons = list_lesson_dirs(phase)
    return choose_lesson(lessons)


def main() -> None:
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    lesson_dir = choose_lesson_path(arg)
    run_interactive_reader(lesson_dir)


if __name__ == '__main__':
    main()
