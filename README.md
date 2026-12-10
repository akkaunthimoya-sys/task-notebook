# Task Notebook

A lightweight local task list built with Python and SQLite. No dependencies or accounts required.

```sh
python tasks.py add "Prepare the report"
python tasks.py list
python tasks.py done 1
```

Use `--db /path/to/tasks.sqlite3` before the command to select where tasks are stored. Back up the database file to preserve your tasks.
