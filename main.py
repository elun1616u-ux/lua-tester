)
        self.log("--- Запуск скрипта ---")
        try:
            lua = LuaRuntime(unpack_returned_tuples=True)
            
            # Подключаем вывод print и warn в окно программы
            def py_print(*args):
                self.log(" ".join(str(a) for a in args))

            def py_warn(*args):
                self.log("[WARN] " + " ".join(str(a) for a in args))

            lua.globals().print = py_print
            lua.globals().warn = py_warn

            # Заглушки для базовых объектов Roblox (чтобы скрипты не падали при тесте)
            mock_env = """
            Vector3 = {
                new = function(x, y, z)
                    return {X = x or 0, Y = y or 0, Z = z or 0}
                end
            }
            CFrame = {
                new = function(x, y, z)
                    return {X = x or 0, Y = y or 0, Z = z or 0}
                end
            }
            Color3 = {
                fromRGB = function(r, g, b) return {R = r, G = g, B = b} end,
                new = function(r, g, b) return {R = r, G = g, B = b} end
            }
            task = {
                wait = function(t) return t or 0.03 end,
                spawn = function(fn, ...) fn(...) end
            }
            wait = task.wait
            
            local mt = {
                __index = function(t, k)
                    local dummy = setmetatable({}, getmetatable(t))
                    return dummy
                end,
                __call = function(t, ...) return t end
            }
            game = setmetatable({
                GetService = function(self, name)
                    return setmetatable({Name = name}, mt)
                end,
                HttpGet = function(self, url)
                    print("[HttpGet запрос]: " .. tostring(url))
                    return ""
                end
            }, mt)
            workspace = setmetatable({}, mt)
            Enum = setmetatable({}, mt)
            """
            lua.execute(mock_env)
            lua.execute(code)
            self.log("--- Выполнено успешно ---")
        except Exception as e:
            self.log(f"[LUA ERROR] {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LuaTesterApp(root)
    root.mainloop()
