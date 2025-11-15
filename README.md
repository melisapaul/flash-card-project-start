MemoFlip - Flash Card Project
=============================

Overview
--------

MemoFlip is a small Python flash-card project for learning vocabulary. The project stores word lists in CSV files and includes image assets used by the app.

Project structure
-----------------

- `main.py` - Application entry point.
- `data/` - CSV data files used by the app.
  - `french_words.csv` - Original word list.
  - `words_to_learn.csv` - User progress / words remaining.
- `images/` - UI image assets used by the app.

Running the app (Windows PowerShell)
-----------------------------------

1. (Optional) Create and activate a virtual environment:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Run the app from the project root:

```powershell
python main.py
```

Notes
-----

- The project does not include an external `requirements.txt`. It is likely implemented using the Python standard library (e.g., `tkinter`) — if you get an import error, please let the maintainer know which dependency is missing so we can add it.
- Data files are under `data/`. If `words_to_learn.csv` is missing, the app may use `french_words.csv` as the initial dataset.

Contributing
------------

Feel free to open issues or submit pull requests with improvements, tests, or docs updates.

License
-------

No license specified. Contact the project owner for reuse permissions.
