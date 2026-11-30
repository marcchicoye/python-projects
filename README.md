# 🐍 Python Projects

Small Python projects, from beginner to advanced, that I build to learn the language. All the code is my own, written from the project description only.

Project ideas come from [GeeksforGeeks' list of Python projects](https://www.geeksforgeeks.org/python/python-projects-beginner-to-advanced/).

## Projects

| # | Project | Level | Status | What I learned |
|---|---|---|---|---|
| 1 | [Number Guessing Game](01-debutant/number_guessing_game) | Beginner | 🚧 | |

Status: ✅ done · 🚧 in progress · ⏳ to do

## Layout

```
01-debutant/       beginner projects
02-intermediaire/  intermediate projects
03-avance/         advanced projects
_modele/           template to copy for each new project
```

Each project has its own folder with a `README.md`, a `main.py` and at least one test.

## Run a project

```bash
cd 01-debutant/<project>
python3 main.py
python3 -m pytest
```

## Start a new project

```bash
cp -r _modele 01-debutant/<project-name>
```
