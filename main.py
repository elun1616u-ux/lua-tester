name: Build Windows EXE

on:
  workflow_dispatch:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: windows-latest
    steps:
      - name: Скачать код
        uses: actions/checkout@v4

      - name: Установить Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Установить библиотеки
        run: |
          pip install lupa pyinstaller

      - name: Собрать EXE
        run: |
          pyinstaller --onefile --windowed --name LuaTester main.py

      - name: Загрузить готовый файл
        uses: actions/upload-artifact@v4
        with:
          name: LuaTester-Windows
          path: dist/LuaTester.exe
