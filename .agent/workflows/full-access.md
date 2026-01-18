---
description: Надати агенту повний доступ до системи для розробки
---
// turbo-all

# Workflow: Full System Access

Цей workflow дає агенту розширені права для розробки.

## Кроки:

1. Копіювання файлів на робочий стіл користувача:
```bash
cp <source> ~/Desktop/
chmod +x ~/Desktop/<file>
```

2. Встановлення системних пакетів:
```bash
sudo apt-get install -y <package>
```

3. Редагування системних конфігів:
```bash
sudo nano /etc/<config>
```

4. Запуск сервісів:
```bash
sudo systemctl start <service>
```

## Дозволені шляхи:
- `/home/w/` - весь домашній каталог
- `/home/w/Desktop/` - робочий стіл
- `/tmp/` - тимчасові файли
- `/opt/` - встановлення програм

## Примітки:
- Агент може виконувати команди з `SafeToAutoRun=true` для цього workflow
- Всі дії логуються в `~/.gemini/antigravity/logs/`
