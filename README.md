# 🐍 Python Projects

Small Python projects, from beginner to advanced, that I build to learn the language. All the code is my own, written from the project description only.

Project ideas come from [GeeksforGeeks' list of Python projects](https://www.geeksforgeeks.org/python/python-projects-beginner-to-advanced/).

## Projects

| # | Project | Level | Status  | What I learned |
|---|---|---|:-------:|----------------|
| 1 | [Number Guessing Game](01-beginner/number_guessing_game) | Beginner |    ✅    | str, string    |
| 2 | [Character Grid Decoder](01-beginner/character-grid-decoder) | Beginner |   🚧    | requests, BeautifulSoup, sorting with a key |
| 3 | [Word Guessing Game](01-beginner/word_guessing_game) | Beginner |    ✅    | set, join, splitting code into testable functions |

Status: ✅ done · 🚧 in progress · ⏳ to do

## Layout

```
01-beginner/      beginner projects
02-intermediate/  intermediate projects
03-advanced/      advanced projects
_template/        template to copy for each new project
```

Each project has its own folder with a `README.md`, a `main.py` and at least one test.

## Run a project

```bash
cd 01-beginner/<project>
python3 main.py
python3 -m unittest -v
```

## Start a new project

```bash
cp -r _template 01-beginner/<project-name>
```
