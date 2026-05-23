import tkinter as tk
from tkinter import messagebox
import time

from server import MapServer
from visual import MazeVisualizer
from algo import bfs_find_object, greedy_shortest, bfs_shortest


class RobotMissionApp:
    def __init__(self, master, rows, cols):
        self.master = master
        self.map_server = MapServer(rows=rows, cols=cols)
        self.visualizer = MazeVisualizer(master, self.map_server, cell_size=40, main_app=self)

        self.log_output = []
        self.current_pos = (self.map_server.start_x, self.map_server.start_y)

    # ======================================================
    # زر BFS / زر Greedy : لازم يصير S -> O -> T
    # ======================================================
    def run_s_o_t(self, algo_type):
        ms = self.map_server
        start = (ms.start_x, ms.start_y)
        target = (ms.target_x, ms.target_y)

        self.visualizer.draw_maze()
        self.current_pos = start

        ANIMATION_DELAY = 0.18

        # 1) LOCATE OBJECT (Unknown goal) — BFS Find Object (لازم)
        path_to_obj, explored1, nodes1, obj_loc = bfs_find_object(ms, self.current_pos)
        if not path_to_obj:
            messagebox.showinfo("Result", "No object found in this maze.")
            return

        # لون مرحلة الذهاب للـObject حسب الزر (BFS=أزرق، Greedy=برتقالي)
        go_color = "blue" if algo_type == "bfs" else "orange"

        self.visualizer.animate_path(path_to_obj, color=go_color, delay=ANIMATION_DELAY)
        self.current_pos = obj_loc

        # 2) DELIVER OBJECT (Object -> Target) using selected algorithm
        if algo_type == "bfs":
            path_to_target, nodes2 = bfs_shortest(ms, obj_loc, target)
        else:
            path_to_target, nodes2 = greedy_shortest(ms, obj_loc, target)

        if not path_to_target:
            messagebox.showerror("Error", "Could not reach target from object!")
            return

        # ✅ هنا “شايل object” -> نطلع Glow أخضر بسيط على المسار
        self.visualizer.animate_path(
            path_to_target,
            color=go_color,
            glow_color="green",
            delay=ANIMATION_DELAY
        )

        # Update state (object collected)
        ms.getRoom(obj_loc[0], obj_loc[1])["found"] = 0
        self.current_pos = target

        messagebox.showinfo(
            "Done",
            f"S→O nodes (BFS-find): {nodes1}\n"
            f"O→T nodes ({algo_type.upper()}): {nodes2}\n"
            f"Object delivered to Target ✅"
        )

    # ======================================================
    # Full Mission: (كرر لعدة objects إن وجدت)
    # locate (BFS-find) -> deliver (Greedy) -> return (BFS shortest)
    # مع Glow أخضر وقت التوصيل
    # ======================================================
    def run_mission_sequence(self):
        ms = self.map_server
        start = (ms.start_x, ms.start_y)
        target = (ms.target_x, ms.target_y)

        self.visualizer.draw_maze()
        self.current_pos = start
        self.log_output = []
        delivery_count = 0

        ANIMATION_DELAY = 0.18

        while True:
            # 1) locate object (BFS-find)
            path_to_obj, explored1, nodes1, obj_loc = bfs_find_object(ms, self.current_pos)
            if not path_to_obj:
                break

            self.visualizer.animate_path(path_to_obj, color="blue", delay=ANIMATION_DELAY)

            # 2) deliver (Greedy) + ✅ Glow أخضر
            path_to_target, nodes2 = greedy_shortest(ms, obj_loc, target)
            if not path_to_target:
                messagebox.showerror("Error", "Could not reach target during delivery!")
                return

            self.visualizer.animate_path(
                path_to_target,
                color="orange",
                glow_color="green",
                delay=ANIMATION_DELAY
            )

            ms.getRoom(obj_loc[0], obj_loc[1])["found"] = 0
            self.current_pos = target
            delivery_count += 1

            # 3) return (BFS shortest)
            path_back, nodes3 = bfs_shortest(ms, self.current_pos, start)
            self.visualizer.animate_path(path_back, color="purple", delay=ANIMATION_DELAY)
            self.current_pos = start

            self.log_output.append(
                f"Cycle {delivery_count}: S→O BFS nodes={nodes1} | O→T Greedy nodes={nodes2} | Return BFS nodes={nodes3}"
            )

            time.sleep(0.25)

        msg = "Mission Complete!\n" \
              f"Total Deliveries: {delivery_count}\n\n" + "\n".join(self.log_output)
        messagebox.showinfo("Mission Complete", msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = RobotMissionApp(root, rows=12, cols=12)
    root.mainloop()
