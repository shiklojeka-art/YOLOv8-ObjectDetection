---
description: Швидке створення desktop-додатку з GUI
---
// turbo-all

# Workflow: Create Desktop App

Швидке створення нового desktop-додатку.

## Кроки:

1. Створити структуру:
```bash
mkdir -p ~/Desktop/<app_name>/{ui,core,assets}
touch ~/Desktop/<app_name>/{main.py,config.py,requirements.txt}
touch ~/Desktop/<app_name>/ui/__init__.py
touch ~/Desktop/<app_name>/core/__init__.py
```

2. Базові залежності:
```
PySide6
opencv-python-headless
numpy
requests
```

3. Створити .desktop файл:
```ini
[Desktop Entry]
Name=<App Name>
Exec=python3 ~/Desktop/<app_name>/main.py
Icon=utilities-terminal
Terminal=false
Type=Application
```

4. Встановити та запустити:
```bash
cd ~/Desktop/<app_name>
pip install -r requirements.txt
python3 main.py
```
