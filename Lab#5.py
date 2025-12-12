import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from heapq import heappush, heappop
import time


class DijkstraApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Маршрути між містами України – алгоритм Дейкстри")
        self.geometry("1150x700")
        self.minsize(1050, 650)

        # ----- Тема оформлення ttk -----
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        # ----- Дані графа -----
        self.cities = {
            "Луцьк": (165, 118), "Львів": (116, 214), "Ужгород": (68, 303),
            "Івано-Франківськ": (147, 292), "Тернопіль": (186, 240), "Чернівці": (199, 320),
            "Хмельницький": (254, 245), "Рівне": (220, 136), "Житомир": (321, 164),
            "Вінниця": (331, 262), "Київ": (421, 160), "Черкаси": (474, 230),
            "Чернігів": (482, 113), "Суми": (585, 126), "Полтава": (574, 202),
            "Кропивницький": (480, 300), "Дніпро": (600, 285), "Харків": (694, 203),
            "Одеса": (421, 430), "Миколаїв": (486, 400), "Херсон": (500, 430),
            "Запоріжжя": (630, 342), "Донецьк": (740, 340), "Луганськ": (814, 272),
            "Сімферополь": (580, 534), "Мелітополь": (639, 418),
            "Кривий Ріг": (550, 340), "Умань": (415, 262), "Маріуполь": (720, 403),
            "Севастополь": (565, 580)
        }

        self.edges = {
            "Луцьк": {"Львів": 151, "Рівне": 74},
            "Ужгород": {"Львів": 268, "Івано-Франківськ": 270},
            "Львів": {"Ужгород": 268, "Івано-Франківськ": 135, "Луцьк": 151,
                      "Тернопіль": 127, "Рівне": 211},
            "Івано-Франківськ": {"Ужгород": 270, "Львів": 135,
                                 "Тернопіль": 133, "Чернівці": 134},
            "Тернопіль": {"Львів": 127, "Івано-Франківськ": 133,
                          "Чернівці": 173, "Рівне": 154, "Хмельницький": 112},
            "Чернівці": {"Івано-Франківськ": 134, "Тернопіль": 173,
                         "Вінниця": 272, "Хмельницький": 188},
            "Рівне": {"Львів": 211, "Луцьк": 74, "Тернопіль": 154, "Житомир": 188},
            "Хмельницький": {"Тернопіль": 112, "Чернівці": 188,
                             "Вінниця": 121, "Житомир": 192},
            "Вінниця": {"Чернівці": 272, "Хмельницький": 121, "Житомир": 153,
                        "Київ": 262, "Умань": 161},
            "Житомир": {"Рівне": 188, "Хмельницький": 192,
                        "Вінниця": 153, "Київ": 139},
            "Київ": {"Вінниця": 262, "Житомир": 139, "Чернігів": 157,
                     "Черкаси": 196, "Полтава": 352, "Умань": 210},
            "Одеса": {"Миколаїв": 135, "Умань": 296},
            "Черкаси": {"Київ": 196, "Умань": 186},
            "Чернігів": {"Київ": 157, "Суми": 309},
            "Суми": {"Чернігів": 309, "Полтава": 177, "Харків": 186},
            "Полтава": {"Харків": 143, "Суми": 177, "Київ": 352,
                        "Черкаси": 242, "Дніпро": 184, "Кропивницький": 252},
            "Кропивницький": {"Миколаїв": 183, "Дніпро": 246,
                              "Кривий Ріг": 119, "Умань": 166, "Полтава": 252},
            "Дніпро": {"Харків": 218, "Запоріжжя": 85, "Донецьк": 249,
                       "Кропивницький": 246, "Полтава": 184, "Кривий Ріг": 146},
            "Харків": {"Луганськ": 339, "Донецьк": 335, "Суми": 186,
                       "Дніпро": 218, "Полтава": 143},
            "Миколаїв": {"Одеса": 135, "Херсон": 67,
                         "Кропивницький": 183, "Кривий Ріг": 190},
            "Херсон": {"Миколаїв": 67},
            "Запоріжжя": {"Дніпро": 85, "Донецьк": 234,
                          "Кривий Ріг": 183, "Мелітополь": 135},
            "Донецьк": {"Запоріжжя": 234, "Дніпро": 249,
                        "Луганськ": 155, "Харків": 335, "Маріуполь": 114},
            "Луганськ": {"Харків": 339, "Донецьк": 155},
            "Сімферополь": {"Мелітополь": 247, "Севастополь": 88},
            "Мелітополь": {"Сімферополь": 247, "Запоріжжя": 135,
                           "Маріуполь": 192},
            "Кривий Ріг": {"Миколаїв": 190, "Дніпро": 146,
                           "Кропивницький": 119, "Запоріжжя": 183},
            "Умань": {"Вінниця": 161, "Київ": 210, "Кропивницький": 166,
                      "Одеса": 296, "Черкаси": 186},
            "Маріуполь": {"Мелітополь": 192, "Донецьк": 114},
            "Севастополь": {"Сімферополь": 88}
        }

        self.graph_image = None
        self.drawn_cities = {}
        self.drawn_edges = []

        # змінні вибору
        self.start_city = tk.StringVar(value="")
        self.end_city = tk.StringVar(value="")

        # ----- Компоновка: ліва панель + полотно -----
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.left_panel = ttk.Frame(self, padding=8)
        self.left_panel.grid(row=0, column=0, sticky="ns")

        self.right_panel = ttk.Frame(self, padding=(4, 8, 8, 8))
        self.right_panel.grid(row=0, column=1, sticky="nsew")
        self.right_panel.grid_rowconfigure(0, weight=1)
        self.right_panel.grid_columnconfigure(0, weight=1)

        self.create_controls()
        self.create_canvas()
        self.initialize_graph()

        # кліки по карті
        self.canvas.bind("<Button-1>", self.on_left_click)   # видалення міста
        self.canvas.bind("<Button-3>", self.on_right_click)  # додавання міста

    # -------------------------------------------------
    #   Створення елементів керування
    # -------------------------------------------------
    def create_controls(self):
        # Блок "Маршрут"
        route_frame = ttk.LabelFrame(self.left_panel, text="Пошук маршруту", padding=6)
        route_frame.grid(row=0, column=0, sticky="new")

        ttk.Label(route_frame, text="Початкове місто:").grid(row=0, column=0, sticky="w", pady=(0, 2))
        self.start_combo = ttk.Combobox(
            route_frame, textvariable=self.start_city, state="readonly", width=22
        )
        self.start_combo.grid(row=1, column=0, padx=2, pady=(0, 4))

        ttk.Label(route_frame, text="Кінцеве місто:").grid(row=2, column=0, sticky="w")
        self.end_combo = ttk.Combobox(
            route_frame, textvariable=self.end_city, state="readonly", width=22
        )
        self.end_combo.grid(row=3, column=0, padx=2, pady=(0, 6))

        ttk.Button(route_frame, text="Знайти найкоротший шлях",
                   command=self.run_dijkstra).grid(row=4, column=0, pady=4, sticky="ew")

        ttk.Separator(self.left_panel, orient="horizontal").grid(
            row=1, column=0, sticky="ew", pady=6
        )

        # Блок "Редагування графа"
        edit_frame = ttk.LabelFrame(self.left_panel, text="Редагування графа", padding=6)
        edit_frame.grid(row=2, column=0, sticky="new")

        # --- Нова вершина з координатами ---
        ttk.Label(edit_frame, text="Нове місто (назва):").grid(row=0, column=0, sticky="w")
        self.new_city_entry = ttk.Entry(edit_frame, width=22)
        self.new_city_entry.grid(row=1, column=0, pady=(0, 4), sticky="ew")

        coord_frame = ttk.Frame(edit_frame)
        coord_frame.grid(row=2, column=0, sticky="ew", pady=(0, 4))

        ttk.Label(coord_frame, text="X:").grid(row=0, column=0, sticky="w")
        self.new_city_x_entry = ttk.Entry(coord_frame, width=6)
        self.new_city_x_entry.grid(row=0, column=1, padx=(2, 6))

        ttk.Label(coord_frame, text="Y:").grid(row=0, column=2, sticky="w")
        self.new_city_y_entry = ttk.Entry(coord_frame, width=6)
        self.new_city_y_entry.grid(row=0, column=3, padx=(2, 0))

        ttk.Button(edit_frame, text="Додати вершину",
                   command=self.add_city_from_entry).grid(row=3, column=0, pady=(0, 6), sticky="ew")

        # --- Видалення вершини ---
        ttk.Label(edit_frame, text="Видалити місто (назва):").grid(row=4, column=0, sticky="w")
        self.remove_city_entry = ttk.Entry(edit_frame, width=22)
        self.remove_city_entry.grid(row=5, column=0, pady=(0, 4), sticky="ew")
        ttk.Button(edit_frame, text="Видалити вершину",
                   command=self.remove_city_from_entry).grid(row=6, column=0, pady=(0, 6), sticky="ew")

        ttk.Separator(edit_frame).grid(row=7, column=0, sticky="ew", pady=4)

        # --- Переміщення міста ---
        move_frame = ttk.LabelFrame(edit_frame, text="Перемістити місто", padding=4)
        move_frame.grid(row=8, column=0, sticky="ew", pady=(4, 4))

        ttk.Label(move_frame, text="Місто:").grid(row=0, column=0, sticky="w")
        self.move_city_name_entry = ttk.Entry(move_frame, width=18)
        self.move_city_name_entry.grid(row=1, column=0, pady=(0, 4), sticky="w")

        ttk.Label(move_frame, text="Нові координати:").grid(row=2, column=0, sticky="w", pady=(2, 0))
        coord_move = ttk.Frame(move_frame)
        coord_move.grid(row=3, column=0, sticky="w", pady=(0, 4))

        ttk.Label(coord_move, text="X:").grid(row=0, column=0, sticky="w")
        self.move_city_x_entry = ttk.Entry(coord_move, width=6)
        self.move_city_x_entry.grid(row=0, column=1, padx=(2, 6))

        ttk.Label(coord_move, text="Y:").grid(row=0, column=2, sticky="w")
        self.move_city_y_entry = ttk.Entry(coord_move, width=6)
        self.move_city_y_entry.grid(row=0, column=3, padx=(2, 0))

        ttk.Button(move_frame, text="Перемістити",
                   command=self.move_city_from_entry).grid(row=4, column=0, sticky="ew", pady=(2, 0))

        ttk.Separator(edit_frame).grid(row=9, column=0, sticky="ew", pady=4)

        # --- Додавання/видалення ребра ---
        edge_inner = ttk.Frame(edit_frame)
        edge_inner.grid(row=10, column=0, sticky="ew", pady=(2, 0))

        ttk.Label(edge_inner, text="Ребро: місто 1").grid(row=0, column=0, sticky="w")
        self.edge_a_entry = ttk.Entry(edge_inner, width=18)
        self.edge_a_entry.grid(row=1, column=0, pady=(0, 4), sticky="w")

        ttk.Label(edge_inner, text="місто 2").grid(row=2, column=0, sticky="w")
        self.edge_b_entry = ttk.Entry(edge_inner, width=18)
        self.edge_b_entry.grid(row=3, column=0, pady=(0, 4), sticky="w")

        ttk.Label(edge_inner, text="відстань, км").grid(row=4, column=0, sticky="w")
        self.edge_dist_entry = ttk.Entry(edge_inner, width=10)
        self.edge_dist_entry.grid(row=5, column=0, pady=(0, 4), sticky="w")

        ttk.Button(edge_inner, text="Додати ребро",
                   command=self.add_edge).grid(row=6, column=0, pady=(0, 3), sticky="ew")
        ttk.Button(edge_inner, text="Видалити ребро",
                   command=self.remove_edge).grid(row=7, column=0, pady=(0, 3), sticky="ew")

        # Підказка
        hint = ttk.Label(
            self.left_panel,
            text="Підказка:\nПКМ по карті – додати місто\nЛКМ по місту – видалити його.",
            justify="left"
        )
        hint.grid(row=3, column=0, sticky="sw", pady=(12, 0))

        self.left_panel.grid_rowconfigure(3, weight=1)

    # -------------------------------------------------
    #   Полотно
    # -------------------------------------------------
    def create_canvas(self):
        canvas_frame = ttk.Frame(self.right_panel)
        canvas_frame.grid(row=0, column=0, sticky="nsew")

        canvas_frame.grid_rowconfigure(0, weight=1)
        canvas_frame.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(
            canvas_frame, bg="white", highlightthickness=1, highlightbackground="#888"
        )
        self.canvas.grid(row=0, column=0, sticky="nsew")

        # Спроба завантажити фон-карту
        try:
            self.graph_image = tk.PhotoImage(file="ukrainian map1.png")
            self.canvas.create_image(0, 0, anchor="nw", image=self.graph_image)
        except Exception:
            self.graph_image = None

    # -------------------------------------------------
    #   Малювання графа
    # -------------------------------------------------
    def initialize_graph(self):
        self.canvas.delete("all")
        if self.graph_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.graph_image)

        self.drawn_cities.clear()
        self.drawn_edges.clear()

        # ребра + підписи
        for a, neighbors in list(self.edges.items()):
            if a not in self.cities:
                continue
            x1, y1 = self.cities[a]
            for b, dist in neighbors.items():
                if b not in self.cities:
                    continue
                x2, y2 = self.cities[b]
                if a <= b:  # щоб не дублювати
                    line = self.canvas.create_line(x1, y1, x2, y2, fill="#8a8a8a", width=2)
                    self.drawn_edges.append(line)
                    midx, midy = (x1 + x2) / 2, (y1 + y2) / 2
                    self.canvas.create_text(midx, midy, text=str(dist),
                                            fill="#303030", font=("Arial", 8, "bold"))

        # вершини
        for name, (x, y) in self.cities.items():
            r = 7
            oval = self.canvas.create_oval(x - r, y - r, x + r, y + r,
                                           fill="#005bbb", outline="#003f7a", width=1.5)
            label = self.canvas.create_text(x + 10, y - 10, text=name, anchor="w",
                                            font=("Arial", 9, "bold"), fill="#111")
            self.drawn_cities[name] = (oval, label)

        self.refresh_city_lists()

    def refresh_city_lists(self):
        values = sorted(self.cities.keys())
        self.start_combo["values"] = values
        self.end_combo["values"] = values

    # -------------------------------------------------
    #   Маніпуляції з вершинами/ребрами (через поля)
    # -------------------------------------------------
    def add_city_from_entry(self):
        name = self.new_city_entry.get().strip()
        if not name:
            messagebox.showerror("Помилка", "Введіть назву міста.")
            return
        if name in self.cities:
            messagebox.showinfo("Інформація", "Таке місто вже існує.")
            return

        x_text = self.new_city_x_entry.get().strip()
        y_text = self.new_city_y_entry.get().strip()

        # Якщо координати не введені – ставимо приблизно в центр
        if not x_text or not y_text:
            x, y = 480, 330
        else:
            try:
                x = int(x_text)
                y = int(y_text)
            except ValueError:
                messagebox.showerror("Помилка", "Координати X та Y мають бути цілими числами.")
                return

        self.cities[name] = (x, y)
        if name not in self.edges:
            self.edges[name] = {}
        self.initialize_graph()
        messagebox.showinfo("Готово", f"Місто '{name}' додано в точку ({x}, {y}).")

    def remove_city_from_entry(self):
        name = self.remove_city_entry.get().strip()
        if not name:
            messagebox.showerror("Помилка", "Введіть назву міста для видалення.")
            return
        if name not in self.cities:
            messagebox.showerror("Помилка", "Такого міста немає в графі.")
            return
        self._delete_city(name)
        messagebox.showinfo("Готово", f"Місто '{name}' видалено.")

    def move_city_from_entry(self):
        name = self.move_city_name_entry.get().strip()
        if not name:
            messagebox.showerror("Помилка", "Введіть назву міста.")
            return
        if name not in self.cities:
            messagebox.showerror("Помилка", "Такого міста немає в графі.")
            return

        x_text = self.move_city_x_entry.get().strip()
        y_text = self.move_city_y_entry.get().strip()

        if not x_text or not y_text:
            messagebox.showerror("Помилка", "Вкажіть нові координати X та Y.")
            return

        try:
            x = int(x_text)
            y = int(y_text)
        except ValueError:
            messagebox.showerror("Помилка", "Координати мають бути цілими числами.")
            return

        self.cities[name] = (x, y)
        self.initialize_graph()
        messagebox.showinfo("Готово", f"Місто '{name}' переміщено в точку ({x}, {y}).")

    def add_edge(self):
        a = self.edge_a_entry.get().strip()
        b = self.edge_b_entry.get().strip()
        dist_str = self.edge_dist_entry.get().strip()

        if not a or not b or not dist_str:
            messagebox.showerror("Помилка", "Заповніть усі поля ребра.")
            return
        if a not in self.cities or b not in self.cities:
            messagebox.showerror("Помилка", "Одне або обидва міста відсутні в графі.")
            return
        try:
            d = int(dist_str)
        except ValueError:
            messagebox.showerror("Помилка", "Відстань має бути цілим числом.")
            return

        self.edges.setdefault(a, {})[b] = d
        self.edges.setdefault(b, {})[a] = d
        self.initialize_graph()
        messagebox.showinfo("Готово", f"Додано ребро: {a} ↔ {b} ({d} км)")

    def remove_edge(self):
        a = self.edge_a_entry.get().strip()
        b = self.edge_b_entry.get().strip()

        if not a or not b:
            messagebox.showerror("Помилка", "Вкажіть обидва міста для видалення ребра.")
            return

        removed = False
        if a in self.edges and b in self.edges[a]:
            del self.edges[a][b]
            removed = True
        if b in self.edges and a in self.edges.get(b, {}):
            del self.edges[b][a]
            removed = True

        if removed:
            self.initialize_graph()
            messagebox.showinfo("Готово", f"Ребро {a} ↔ {b} видалено.")
        else:
            messagebox.showerror("Помилка", "Такого ребра не знайдено.")

    # -------------------------------------------------
    #   Клік мишкою по карті
    # -------------------------------------------------
    def on_right_click(self, event):
        # додати вершину по ПКМ
        name = simpledialog.askstring("Нове місто", "Введіть назву міста:")
        if not name:
            return
        name = name.strip()
        if not name:
            return
        if name in self.cities:
            messagebox.showerror("Помилка", "Таке місто вже існує.")
            return

        self.cities[name] = (event.x, event.y)
        self.edges.setdefault(name, {})
        self.initialize_graph()

    def on_left_click(self, event):
        # видалити місто по ЛКМ, якщо влучили по ньому
        for city, (x, y) in list(self.cities.items()):
            if abs(event.x - x) <= 8 and abs(event.y - y) <= 8:
                if messagebox.askyesno("Видалення", f"Видалити місто '{city}'?"):
                    self._delete_city(city)
                return

    def _delete_city(self, city):
        if city in self.cities:
            del self.cities[city]
        if city in self.edges:
            del self.edges[city]
        for c in list(self.edges.keys()):
            self.edges[c].pop(city, None)
        self.initialize_graph()

    # -------------------------------------------------
    #   Алгоритм Дейкстри + візуалізація
    # -------------------------------------------------
    def run_dijkstra(self):
        start = self.start_city.get()
        end = self.end_city.get()

        if start not in self.cities or end not in self.cities:
            messagebox.showerror("Помилка", "Оберіть коректні початкове та кінцеве місто.")
            return
        if start == end:
            messagebox.showinfo("Результат", "Початкове та кінцеве місто збігаються.")
            return

        # перед новим запуском перемалюємо граф, щоб прибрати попередній шлях
        self.initialize_graph()

        path, total = self.find_shortest_path(start, end)

        if path is None:
            messagebox.showinfo("Результат", "Шлях між цими містами не знайдено.")
            return

        # анімація шляху червоними лініями
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            x1, y1 = self.cities[a]
            x2, y2 = self.cities[b]
            self.canvas.create_line(x1, y1, x2, y2, fill="red", width=4)
            self.canvas.update_idletasks()
            time.sleep(0.18)

        # показ результату в окремому вікні
        self.show_result_window(path, total)

    def find_shortest_path(self, start, end):
        dist = {c: float("inf") for c in self.cities}
        dist[start] = 0
        prev = {}
        visited = set()
        pq = [(0, start)]

        while pq:
            cur_dist, cur = heappop(pq)
            if cur in visited:
                continue
            visited.add(cur)

            # легке підсвічування відвіданої вершини
            x, y = self.cities[cur]
            r = 9
            self.canvas.create_oval(
                x - r, y - r, x + r, y + r,
                outline="#1b9e1b", width=2
            )
            self.canvas.update_idletasks()
            time.sleep(0.06)

            if cur == end:
                break

            for nb, w in self.edges.get(cur, {}).items():
                nd = cur_dist + w
                if nd < dist.get(nb, float("inf")):
                    dist[nb] = nd
                    prev[nb] = cur
                    heappush(pq, (nd, nb))

        if dist.get(end, float("inf")) == float("inf"):
            return None, None

        # відновлення шляху
        path = []
        node = end
        while node in prev:
            path.append(node)
            node = prev[node]
        path.append(start)
        path.reverse()
        return path, dist[end]

    # -------------------------------------------------
    #   Вікно з результатом
    # -------------------------------------------------
    def show_result_window(self, path, total_distance):
        win = tk.Toplevel(self)
        win.title("Результат пошуку найкоротшого шляху")
        win.geometry("420x200")
        win.resizable(False, False)

        ttk.Label(
            win,
            text="Найкоротший шлях:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", padx=10, pady=(10, 4))

        path_str = " → ".join(path)
        text = tk.Text(win, height=4, wrap="word")
        text.pack(fill="both", expand=True, padx=10)
        text.insert("1.0", path_str)
        text.configure(state="disabled")

        ttk.Label(
            win,
            text=f"Загальна відстань: {total_distance} км",
            font=("Arial", 11)
        ).pack(anchor="w", padx=10, pady=(6, 4))

        ttk.Button(win, text="Закрити", command=win.destroy).pack(pady=(4, 10))


if __name__ == "__main__":
    app = DijkstraApp()
    app.mainloop()
