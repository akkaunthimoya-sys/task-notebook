#!/usr/bin/env python3
"""A local SQLite task list; no account or network connection needed."""
import argparse
import sqlite3
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=Path('tasks.sqlite3'))
    commands = parser.add_subparsers(dest='command', required=True)
    add = commands.add_parser('add', help='Add a task')
    add.add_argument('text')
    commands.add_parser('list', help='Show tasks')
    done = commands.add_parser('done', help='Mark a task complete')
    done.add_argument('id', type=int)
    args = parser.parse_args()
    with sqlite3.connect(args.db) as db:
        db.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, text TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)')
        if args.command == 'add':
            if not args.text.strip():
                parser.error('task text cannot be empty')
            cursor = db.execute('INSERT INTO tasks (text) VALUES (?)', (args.text.strip(),))
            print(f'Added task {cursor.lastrowid}')
        elif args.command == 'done':
            cursor = db.execute('UPDATE tasks SET done = 1 WHERE id = ?', (args.id,))
            if not cursor.rowcount:
                parser.exit(1, 'Task not found\n')
            print(f'Completed task {args.id}')
        else:
            for task_id, text, complete in db.execute('SELECT id, text, done FROM tasks ORDER BY id'):
                print(f'{task_id} [{"x" if complete else " "}] {text}')


if __name__ == '__main__':
    main()
