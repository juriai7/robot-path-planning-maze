import tkinter as tk
from tkinter import messagebox
import time

class MazeVisualizer:
    def __init__(self, master, map_server, cell_size=50, main_app=None):
        self.master = master
        self.map_server = map_server
        self.cell_size = cell_size
        self.main_app = main_app

        self.master.title("AI 381 - Robot Path Planning")

        # Canvas
        self.canvas = tk.Canvas(master, bg="white")
        self.canvas.pack(side=tk.TOP, padx=10, pady=10)

        # Buttons
        btn_frame = tk.Frame(master)
        btn_frame.pack(side=tk.BOTTOM, pady=10)

        tk.Button(btn_frame, text="New Maze", command=self.regenerate).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame, text="Run BFS (S→O→T)",
            command=lambda: self.run_algo_handler("bfs")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame, text="Run Greedy (S→O→T)",
            command=lambda: self.run_algo_handler("greedy")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame, text="Run Full Mission",
            command=self.run_mission_handler
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame, text="Save Maze",
            command=lambda: self.map_server.save_maze("maze_data.json")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame, text="Load Maze",
            command=self.load_maze_handler
        ).pack(side=tk.LEFT, padx=5)

        self.robot_id = None
        self.draw_maze()

    # --------------------------------------------------

    def draw_maze(self):
        self.canvas.delete("all")
        rows, cols = self.map_server.getSize()
        self.canvas.config(width=cols * self.cell_size, height=rows * self.cell_size)

        for r in range(rows):
            for c in range(cols):
                x1, y1 = c * self.cell_size, r * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size

                cell = self.map_server.getRoom(r, c)
                walls, found = cell["walls"], cell["found"]

                # cell border
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="#eee")

                # walls [Right, Top, Left, Down]
                if walls[0]: self.canvas.create_line(x2, y1, x2, y2, width=3)
                if walls[1]: self.canvas.create_line(x1, y1, x2, y1, width=3)
                if walls[2]: self.canvas.create_line(x1, y1, x1, y2, width=3)
                if walls[3]: self.canvas.create_line(x1, y2, x2, y2, width=3)

                # items
                cx, cy = x1 + self.cell_size//2, y1 + self.cell_size//2
                rad = self.cell_size//4

                if r == self.map_server.start_x and c == self.map_server.start_y:
                    self.canvas.create_text(cx, cy, text="S", fill="blue", font=("Arial", 12, "bold"))
                elif found == 1:
                    self.canvas.create_oval(cx-rad, cy-rad, cx+rad, cy+rad, fill="green", outline="")
                    self.canvas.create_text(cx, cy, text="O", fill="white", font=("Arial", 10, "bold"))
                elif found == -1:
                    self.canvas.create_rectangle(cx-rad, cy-rad, cx+rad, cy+rad, fill="red", outline="")
                    self.canvas.create_text(cx, cy, text="T", fill="white", font=("Arial", 10, "bold"))

        # robot (hidden initially)
        self.robot_id = self.canvas.create_oval(0, 0, 0, 0, fill="purple", state="hidden")

    # --------------------------------------------------

    def regenerate(self):
        self.map_server.generate_maze()
        self.draw_maze()

    def load_maze_handler(self):
        self.map_server.load_from_file("maze_data.json")
        self.draw_maze()
        messagebox.showinfo("Load", "Maze loaded successfully")

    def run_mission_handler(self):
        if self.main_app:
            self.main_app.run_mission_sequence()
        else:
            messagebox.showerror("Error", "Main application context not available.")

    def run_algo_handler(self, algo):
        if self.main_app:
            self.main_app.run_s_o_t(algo)
        else:
            messagebox.showerror("Error", "Main application context not available.")

    # --------------------------------------------------
    # ✅ Glow trace (ضوء أخضر بسيط) بدون تلوين الخلية كاملة
        # --------------------------------------------------
    # تحريك الروبوت على المسار النهائي
    def animate_path(self, path, color="purple", delay=0.05, glow_color=None):
        if not path:
            return

        self.canvas.itemconfig(self.robot_id, fill=color, state="normal")
        glow_r = max(3, self.cell_size // 8)

        for r, c in path:
            # Glow (مثلاً أخضر وقت حمل الـ Object)
            if glow_color:
                cx = c * self.cell_size + self.cell_size // 2
                cy = r * self.cell_size + self.cell_size // 2
                self.canvas.create_oval(
                    cx - glow_r, cy - glow_r,
                    cx + glow_r, cy + glow_r,
                    outline=glow_color,
                    width=2
                )

            # تحريك الروبوت
            rx1 = c * self.cell_size + 10
            ry1 = r * self.cell_size + 10
            rx2 = rx1 + self.cell_size - 20
            ry2 = ry1 + self.cell_size - 20

            self.canvas.coords(self.robot_id, rx1, ry1, rx2, ry2)
            self.master.update()
            time.sleep(delay)

    # --------------------------------------------------
    # 🔵 إظهار استكشاف BFS (طبقة طبقة)
    def animate_exploration(self, explored, color="lightblue", delay=0.02):
        glow_r = max(3, self.cell_size // 10)

        for r, c in explored:
            cx = c * self.cell_size + self.cell_size // 2
            cy = r * self.cell_size + self.cell_size // 2

            self.canvas.create_oval(
                cx - glow_r, cy - glow_r,
                cx + glow_r, cy + glow_r,
                fill=color,
                outline=""
            )

            self.master.update()
            time.sleep(delay)
