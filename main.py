import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import os
from lupa import LuaRuntime

class LuaTesterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Roblox Lua Logic Tester")
        self.root.geometry("750x550")
        self.root.configure(bg="#1e1e1e")

        top_frame = tk.Frame(root, bg="#1e1e1e")
        top_frame.pack(fill=tk.X, padx=10, pady=8)

        tk.Label(top_frame, text="Путь к файлу / приложению:", bg="#1e1e1e", fg="#cccccc").pack(side=tk.LEFT)
        self.path_var = tk.StringVar()
        self.path_entry = tk.Entry(top_frame, textvariable=self.path_var, bg="#2d2d2d", fg="#ffffff", insertbackground="white")
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        tk.Button(top_frame, text="Обзор...", command=self.browse_file, bg="#3c3f41", fg="white").pack(side=tk.LEFT, padx=2)
        tk.Button(top_frame, text="Запустить файл", command=self.launch_target, bg="#2e7d32", fg="white").pack(side=tk.LEFT, padx=2)

        tk.Label(root, text="Lua скрипт:", bg="#1e1e1e", fg="#cccccc", anchor="w").pack(fill=tk.X, padx=10)
        self.code_area = scrolledtext.ScrolledText(root, height=15, bg="#252526", fg="#d4d4d4", insertbackground="white", font=("Consolas", 11))
        self.code_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=4)
        self.code_area.insert(tk.END, '-- Вставь Lua код сюда\nprint("Тест запущен!")\nwarn("Проверка warn")\nlocal v = Vector3.new(10, 20, 30)\nprint("Координаты:", v.X, v.Y, v.Z)\n')

        btn_frame = tk.Frame(root, bg="#1e1e1e")
        btn_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(btn_frame, text="▶ Выполнить Lua", command=self.run_lua, bg="#0e639c", fg="white", font=("Arial", 10, "bold"), padx=12).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text="📂 Загрузить .lua / .txt", command=self.load_script_file, bg="#3c3f41", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Очистить консоль", command=self.clear_console, bg="#3c3f41", fg="white").pack(side=tk.RIGHT)

        tk.Label(root, text="Консоль вывода:", bg="#1e1e1e", fg="#cccccc", anchor="w").pack(fill=tk.X, padx=10)
        self.console = scrolledtext.ScrolledText(root, height=8, bg="#181818", fg="#4ec9b0", font=("Consolas", 10), state=tk.DISABLED)
        self.console.pack(fill=tk.BOTH, expand=False, padx=10, pady=(4, 10))

    def log(self, text):
        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END, str(text) + "\n")
        self.console.see(tk.END)
        self.console.config(state=tk.DISABLED)

    def clear_console(self):
        self.console.config(state=tk.NORMAL)
        self.console.delete(1.0, tk.END)
        self.console.config(state=tk.DISABLED)

    def browse_file(self):
        path = filedialog.askopenfilename(title="Выберите файл или программу")
        if path:
            self.path_var.set(path)

    def launch_target(self):
        path = self.path_var.get().strip()
        if not path or not os.path.exists(path):
            messagebox.showerror("Ошибка", "Укажите существующий путь к файлу!")
            return
        try:
            os.startfile(path)
            self.log(f"[SYSTEM] Запущен файл: {path}")
        except Exception as e:
            self.log(f"[ERROR] Не удалось запустить: {e}")

    def load_script_file(self):
        path = filedialog.askopenfilename(filetypes=[("Lua & Text files", "*.lua *.txt"), ("All files", "*.*")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                self.code_area.delete(1.0, tk.END)
                self.code_area.insert(tk.END, f.read())
            self.log(f"[SYSTEM] Загружен скрипт: {os.path.basename(path)}")

    def run_lua(self):
        code = self.code_area.get(1.0, tk.END)
        self.log("--- Запуск скрипта ---")
        try:
            lua = LuaRuntime(unpack_returned_tuples=True)

            def py_print(*args):
                self.log("
