import matplotlib.patheffects as patheffects
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import math
import matplotlib
matplotlib.use('TkAgg')

AREAS = {
    'El Siouf':      (31.2440, 29.9850),
    'El 3wayed':     (31.2367, 29.9975),
    'El Manshiya':   (31.1999, 29.8940),
    'El Shatby':     (31.2087, 29.9163),
    'El Rasafa':     (31.2150, 29.9200),
    'M7atet Masr':   (31.1954, 29.9042),
    'El Falaki':     (31.2330, 29.9980),
    'Abis':          (31.1700, 30.0300),
    'Sidi Gaber':    (31.2192, 29.9425),
    'Victoria':      (31.2525, 29.9790),
    '3zbet Sa3d':    (31.2290, 29.9630),
    'Karmooz':       (31.1895, 29.9065),
    'El Hadara':     (31.2060, 29.9520),
    'El Sa3a':       (31.2675, 29.9985),
    'Share3 45.':    (31.2810, 30.0150),
    'Roushdy':       (31.2245, 29.9530),
    'Bokla':         (31.2350, 29.9605),
    'Green Plaza':   (31.2155, 29.9550),
    'El Ibrahimiya': (31.2140, 29.9300),
    'Smouha':        (31.2150, 29.9555),
    'El Mamoura':    (31.2512, 29.8765),
    'Stanley':       (31.2834, 30.0543),
    'El Nakhil':     (31.1654, 29.9876),
    'Sidi Bishr':    (31.3012, 30.1234),
    'Abu Qir':       (31.3456, 30.1876),
    'El Dekheila':   (31.2123, 29.8543),
}

FARES = {
    'El Siouf': [
        ('El 3wayed', 5.5),
        ('Victoria', 6),
    ],
    'El 3wayed': [
        ('El Siouf', 5.5),
        ('3zbet Sa3d', 7.5),
        ('Karmooz', 10),
        ('El Hadara', 8),
        ('El Falaki', 5),
        ('Sidi Gaber', 6),
    ],
    '3zbet Sa3d': [
        ('El 3wayed', 7.5),
        ('El Sa3a', 9),
        ('Sidi Gaber', 6),
        ('Smouha', 7),
    ],
    'El Sa3a': [
        ('3zbet Sa3d', 9),
        ('El Shatby', 9),
        ('El Manshiya', 9),
        ('M7atet Masr', 9),
    ],
    'Victoria': [
        ('El Siouf', 6),
        ('El 3wayed', 7),
        ('Abis', 7),
        ('El Falaki', 6),
        ('Sidi Bishr', 6),
    ],
    'El Falaki': [
        ('Victoria', 6),
        ('El 3wayed', 5),
        ('El Sa3a', 5),
        ('El Ibrahimiya', 6),
        ('Smouha', 7),
        ('Sidi Gaber', 8),
        ('Roushdy', 8),
        ('Bokla', 9),
    ],
    'Karmooz': [
        ('El 3wayed', 10),
        ('M7atet Masr', 6),
    ],
    'El Hadara': [
        ('El 3wayed', 8),
        ('Smouha', 6),
    ],
    'Abis': [
        ('Victoria', 7),
        ('Abu Qir', 8),
    ],
    'Sidi Gaber': [
        ('3zbet Sa3d', 6),
        ('El Falaki', 8),
        ('Roushdy', 4),
        ('Stanley', 4),
    ],
    'El Manshiya': [
        ('El Sa3a', 9),
        ('M7atet Masr', 5),
        ('Karmooz', 5),
    ],
    'El Ibrahimiya': [
        ('El Rasafa', 6),
        ('El Falaki', 6),
        ('El Shatby', 4),
    ],
    'El Rasafa': [
        ('El Ibrahimiya', 6),
        ('Smouha', 6),
        ('Sidi Gaber', 8),
        ('Roushdy', 8),
    ],
    'Smouha': [
        ('El Rasafa', 6),
        ('El Falaki', 7),
        ('3zbet Sa3d', 7),
        ('Green Plaza', 3),
    ],
    'Roushdy': [
        ('El Rasafa', 8),
        ('El Falaki', 8),
        ('Sidi Gaber', 4),
        ('Stanley', 3),
    ],
    'Bokla': [
        ('El Falaki', 9),
        ('Stanley', 4),
    ],
    'M7atet Masr': [
        ('El Sa3a', 9),
        ('El Manshiya', 5),
        ('Karmooz', 6),
        ('El Shatby', 4),
    ],
    'El Shatby': [
        ('El Sa3a', 9),
        ('M7atet Masr', 4),
        ('El Ibrahimiya', 4),
    ],
    'Sidi Bishr': [
        ('Victoria', 6),
        ('Stanley', 4),
        ('Abu Qir', 3),
    ],
    'Stanley': [
        ('Sidi Gaber', 4),
        ('Roushdy', 3),
        ('Bokla', 4),
        ('Sidi Bishr', 4),
    ],
    'Abu Qir': [
        ('Sidi Bishr', 3),
        ('Abis', 8),
    ],
    'Green Plaza': [
        ('Smouha', 3),
    ],
    'El Mamoura': [
        ('Sidi Bishr', 5),
    ],
    'El Nakhil': [
        ('El Dekheila', 6),
    ],
    'El Dekheila': [
        ('El Nakhil', 6),
        ('Karmooz', 8),
    ],
}

# ===== GLOWING BLUE OCEAN PALETTE =====
BG_DARK = "#050B1E"
BG_MAIN = "#0A1F3D"
BG_SECOND = "#102F57"
BG_MID = "#1B4C7A"
BG_LIGHT = "#2D6DA3"

ACCENT = "#00D4FF"
ACCENT_2 = "#3B82F6"
ACCENT_3 = "#7DD3FC"

SOFT = "#BFE9FF"
TEXT = "#FFFFFF"
TEXT_SOFT = "#A9D6FF"

MAP_BG = BG_DARK

# ── Colors that match the legend box exactly ──────────────────────────────
ROUTE_MAIN = "#00FF88"   # best-route line  → green as shown in legend
NODE_START = "#00D4FF"   # start node       → cyan  as shown in legend
NODE_GOAL = "#0C9244"   # goal node        → green as shown in legend
NODE_ON = "#6A054F"   # on-route node    → purple as shown in legend
NODE_OFF = BG_MID      # regular node


def heuristic(a, b):
    return 0


def astar(start, goal):
    heap = [(0, start)]
    came_from = {}
    g_score = {start: 0}
    visited = set()
    while heap:
        _, current = heapq.heappop(heap)
        if current == goal:
            path = []
            while current in came_from:
                path.insert(0, current)
                current = came_from[current]
            path.insert(0, start)
            return path, g_score[goal]
        if current in visited:
            continue
        visited.add(current)
        for neighbor, cost in FARES.get(current, []):
            if neighbor in visited:
                continue
            tentative_g = g_score[current] + cost
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                heapq.heappush(
                    heap, (tentative_g + heuristic(neighbor, goal), neighbor))
    return None, 0


class AlexApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexandria Transportation Route — Find Your Fare")
        self.root.geometry("1400x850")
        self.root.configure(bg="#001D39")

        self.path = []
        self.cost = 0
        self.start_var = tk.StringVar(value='El Falaki')
        self.goal_var = tk.StringVar(value='Stanley')

        self.setup_ui()
        self.root.after(100, self.draw_graph)

    def setup_ui(self):
        main_frame = tk.Frame(self.root, bg='#0A4174')
        main_frame.pack(fill=tk.BOTH, expand=True)

        # ── Sidebar ──────────────────────────────────────────────────────────
        sidebar = tk.Frame(main_frame, bg=BG_MAIN, width=300)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)

        tk.Frame(sidebar, bg='#7BBDE8', height=3).pack(fill=tk.X)

        tk.Label(sidebar, text=" ALEX ", font=('Georgia', 18, 'bold'),
                 bg=BG_MAIN, fg=SOFT).pack(pady=(20, 5))
        tk.Label(sidebar, text="TRANSPORTATION ROUTE", font=('Georgia', 10, 'bold'),
                 bg=BG_MAIN, fg=SOFT).pack()

        tk.Frame(sidebar, bg='#7BBDE8', height=1).pack(
            fill=tk.X, padx=20, pady=15)

        sel = tk.Frame(sidebar, bg=BG_MAIN)
        sel.pack(fill=tk.X, padx=15, pady=10)

        tk.Label(sel, text="★ START ★", font=('Arial', 11, 'bold'),
                 bg=BG_MAIN, fg=SOFT).pack(anchor='w')
        tk.Label(sel, text="START AREA:", font=('Arial', 9),
                 bg=BG_MAIN, fg=SOFT).pack(anchor='w', pady=(5, 0))

        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Blue.TCombobox',
                        fieldbackground=BG_SECOND, background=BG_MID,
                        foreground=SOFT, selectbackground=BG_MID,
                        selectforeground=SOFT, arrowcolor=ACCENT)

        self.start_combo = ttk.Combobox(sel, textvariable=self.start_var,
                                        values=sorted(FARES.keys()),
                                        state='readonly', font=('Arial', 9),
                                        width=28, style='Blue.TCombobox')
        self.start_combo.pack(fill=tk.X, pady=5)

        tk.Label(sel, text="⬇", font=('Arial', 14),
                 bg=BG_MAIN, fg=ACCENT).pack(pady=5)

        tk.Label(sel, text="★ GOAL ★", font=('Arial', 11, 'bold'),
                 bg=BG_MAIN, fg=SOFT).pack(anchor='w')
        tk.Label(sel, text="GOAL AREA:", font=('Arial', 9),
                 bg=BG_MAIN, fg=TEXT_SOFT).pack(anchor='w', pady=(5, 0))

        self.goal_combo = ttk.Combobox(sel, textvariable=self.goal_var,
                                       values=sorted(FARES.keys()),
                                       state='readonly', font=('Arial', 9),
                                       width=28, style='Blue.TCombobox')
        self.goal_combo.pack(fill=tk.X, pady=5)

        tk.Button(sel, text="🔍 FIND BEST ROUTE 🔍",
                  font=('Arial', 11, 'bold'), bg=ACCENT, fg=BG_DARK,
                  activebackground=BG_LIGHT, cursor='hand2',
                  relief=tk.RAISED, bd=2, pady=8,
                  command=self.find_route).pack(fill=tk.X, pady=20)

        tk.Frame(sidebar, bg=ACCENT, height=1).pack(
            fill=tk.X, padx=20, pady=10)

        res = tk.Frame(sidebar, bg=BG_SECOND, relief=tk.RAISED, bd=2)
        res.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(res, text="═══ ✦ RESULTS ✦ ═══", font=('Georgia', 11, 'bold'),
                 bg=BG_SECOND, fg=SOFT, pady=8).pack()
        tk.Label(res, text=" Best Route:", font=('Arial', 9, 'bold'),
                 bg=BG_SECOND, fg=TEXT_SOFT).pack(anchor='w', padx=10)

        self.path_label = tk.Label(res, text="—", font=('Arial', 8),
                                   bg=BG_SECOND, fg=SOFT, wraplength=260)
        self.path_label.pack(padx=10, pady=5)

        tk.Label(res, text=" Total Fare:", font=('Arial', 9, 'bold'),
                 bg=BG_SECOND, fg=TEXT_SOFT).pack(anchor='w', padx=10, pady=(10, 0))

        self.fare_label = tk.Label(res, text="0 EGP", font=('Arial', 20, 'bold'),
                                   bg=BG_SECOND, fg=ACCENT)
        self.fare_label.pack(anchor='w', padx=10)

        self.stops_label = tk.Label(res, text="", font=('Arial', 8),
                                    bg=BG_SECOND, fg=TEXT_SOFT)
        self.stops_label.pack(anchor='w', padx=10, pady=(5, 10))

        tk.Label(res, text="A·T·R", font=('Georgia', 9, 'bold'),
                 bg=BG_SECOND, fg=ACCENT).pack(pady=10)

        # ── Map area ─────────────────────────────────────────────────────────
        map_frame = tk.Frame(main_frame, bg=BG_DARK)
        map_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.fig, self.ax = plt.subplots(figsize=(10, 8), dpi=100)
        self.fig.patch.set_facecolor(BG_DARK)
        self.ax.set_facecolor(BG_DARK)

        self.canvas = FigureCanvasTkAgg(self.fig, master=map_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.canvas.mpl_connect("scroll_event",         self.zoom)
        self.canvas.mpl_connect("button_press_event",   self.pan_start)
        self.canvas.mpl_connect("motion_notify_event",  self.pan_move)
        self.canvas.mpl_connect("button_release_event", self.pan_end)

        self.dragging = False
        self.last_pan = None

    def zoom(self, event):
        if event.xdata is None or event.ydata is None:
            return
        factor = 1/1.2 if event.button == 'up' else 1.2
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        self.ax.set_xlim([event.xdata - (xlim[1]-xlim[0])*factor/2,
                          event.xdata + (xlim[1]-xlim[0])*factor/2])
        self.ax.set_ylim([event.ydata - (ylim[1]-ylim[0])*factor/2,
                          event.ydata + (ylim[1]-ylim[0])*factor/2])
        self.canvas.draw_idle()

    def pan_start(self, event):
        if event.inaxes == self.ax:
            self.dragging = True
            self.last_pan = (event.xdata, event.ydata)

    def pan_move(self, event):
        if not self.dragging or event.xdata is None:
            return
        dx = event.xdata - self.last_pan[0]
        dy = event.ydata - self.last_pan[1]
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        self.ax.set_xlim(xlim[0]-dx, xlim[1]-dx)
        self.ax.set_ylim(ylim[0]-dy, ylim[1]-dy)
        self.last_pan = (event.xdata, event.ydata)
        self.canvas.draw_idle()

    def pan_end(self, event):
        self.dragging = False
        self.last_pan = None

    def find_route(self):
        start = self.start_var.get()
        goal = self.goal_var.get()
        if start == goal:
            messagebox.showwarning(
                "Alert", "Start and Goal cannot be the same.")
            return
        path, cost = astar(start, goal)
        if not path:
            messagebox.showerror(
                "Error", f"No path exists between {start} and {goal}!")
            return
        self.path = path
        self.cost = cost
        self.path_label.config(text=" → ".join(path))
        self.fare_label.config(text=f"{cost:.2f} EGP", fg=ACCENT)
        self.stops_label.config(text=f"Number of stops: {len(path)-1}")
        self.draw_graph()
        messagebox.showinfo("Success!",
                            f"Optimal path found.\n\nFrom: {start}\nTo: {goal}\n"
                            f"Cost: {cost:.2f} EGP\nPath: {' → '.join(path)}")

    def draw_graph(self):
        self.ax.clear()
        self.ax.set_facecolor(BG_DARK)

        pos = {name: (lon, lat) for name, (lat, lon) in AREAS.items()}

        all_lats = [lat for lat, _ in AREAS.values()]
        all_lons = [lon for _, lon in AREAS.values()]
        lon_min, lon_max = min(all_lons)-0.05, max(all_lons)+0.05
        lat_min, lat_max = min(all_lats)-0.03, max(all_lats)+0.03

        sea_y = 31.35
        self.ax.fill_between([lon_min, lon_max], [sea_y]*2, [lat_max]*2,
                             color=BG_MID, alpha=0.25)
        self.ax.fill_between([lon_min, lon_max], [lat_min]*2, [sea_y]*2,
                             color=BG_MAIN, alpha=0.9)
        self.ax.text((lon_min+lon_max)/2, sea_y+0.028,
                     "~ Mediterranean Sea ~", ha='center', va='center',
                     fontsize=10, style='italic', color='#6a9aaa', alpha=0.8)

        drawn_edges = set()
        path_set = set(self.path)
        path_edges = [(self.path[i], self.path[i+1])
                      for i in range(len(self.path)-1)] if len(self.path) > 1 else []

        # ── Normal edges ──
        for s, edges in FARES.items():
            if s not in pos:
                continue
            x1, y1 = pos[s]
            for e, _ in edges:
                if e not in pos:
                    continue
                key = tuple(sorted([s, e]))
                if key in drawn_edges:
                    continue
                drawn_edges.add(key)
                x2, y2 = pos[e]
                on = any((s == p1 and e == p2) or (s == p2 and e == p1)
                         for p1, p2 in path_edges)
                if not on:
                    self.ax.plot([x1, x2], [y1, y2],
                                 color="#FFFFFF", lw=1.2, alpha=0.4,
                                 linestyle='--', zorder=2)

        # ── Best route edges → ROUTE_MAIN color ──
        for p1, p2 in path_edges:
            if p1 not in pos or p2 not in pos:
                continue
            x1, y1 = pos[p1]
            x2, y2 = pos[p2]

            fare_cost = None
            for nb, w in FARES.get(p1, []):
                if nb == p2:
                    fare_cost = w
                    break
            if fare_cost is None:
                for nb, w in FARES.get(p2, []):
                    if nb == p1:
                        fare_cost = w
                        break

            mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
            dx, dy = x2-x1, y2-y1
            length = math.hypot(dx, dy)
            if length > 0:
                dx, dy = dx/length, dy/length
                self.ax.plot([x1, x2], [y1, y2],
                             color=ROUTE_MAIN, lw=8, alpha=0.15, zorder=4)
                self.ax.plot([x1, x2], [y1, y2],
                             color=ROUTE_MAIN, lw=3.5, alpha=0.95,
                             solid_capstyle='round', zorder=5)
                self.ax.annotate('',
                                 xy=(mid_x+dx*0.01, mid_y+dy*0.01),
                                 xytext=(mid_x-dx*0.01, mid_y-dy*0.01),
                                 arrowprops=dict(arrowstyle='->',
                                                 color=ROUTE_MAIN,
                                                 lw=3, mutation_scale=10),
                                 zorder=10)
                if fare_cost:
                    self.ax.text(mid_x, mid_y+0.006, f"{fare_cost} EGP",
                                 fontsize=8, ha='center', va='bottom',
                                 color='white', weight='bold',
                                 bbox=dict(boxstyle='round,pad=0.25',
                                           fc=ROUTE_MAIN, ec='white',
                                           lw=1.5, alpha=0.95),
                                 zorder=11)

        # ── Nodes → colors match legend ──
        for name, (x, y) in pos.items():
            is_start = bool(self.path) and self.path[0] == name
            is_goal = bool(self.path) and self.path[-1] == name
            on_path = name in path_set

            if is_start:
                size, color, ec, ew = 230, NODE_START, ACCENT_3,  3
            elif is_goal:
                size, color, ec, ew = 230, NODE_GOAL,  "#7FFFD4", 3
            elif on_path:
                size, color, ec, ew = 170, NODE_ON,    "#D8A0D8", 2.5
            else:
                size, color, ec, ew = 95,  NODE_OFF,   "#2D6DA3", 1.2

            self.ax.scatter(x+0.002, y-0.002, s=size+35,
                            c='black', alpha=0.3, zorder=7)
            self.ax.scatter(x, y, s=size, c=color, edgecolors=ec,
                            linewidth=ew, zorder=8, alpha=0.95)
            self.ax.scatter(x-0.001, y+0.001, s=size*0.12,
                            c=SOFT, alpha=0.25, zorder=9)

            fsz = 9 if (on_path or is_start or is_goal) else 7
            fwt = 'bold' if (on_path or is_start or is_goal) else 'normal'
            tcol = TEXT_SOFT if (on_path or is_start or is_goal) else "#f3f0ed"

            if is_start or is_goal:
                bfc, bec = '#2c1810', ACCENT
            elif on_path:
                bfc, bec = '#2c1810', NODE_ON
            else:
                bfc, bec = '#1a0e08', '#5a3a1a'

            self.ax.text(
                x, y+0.009, name,
                fontsize=fsz, ha='center', va='bottom',
                weight=fwt, color=tcol, zorder=12,
                bbox=dict(boxstyle='round,pad=0.28', fc=bfc, ec=bec,
                          lw=1.2 if on_path else 0.7, alpha=0.92),
                path_effects=[patheffects.withStroke(linewidth=3,
                                                     foreground=BG_DARK)]
            )

            if is_start:
                self.ax.text(x, y+0.026, ' START', fontsize=8,
                             ha='center', va='bottom', weight='bold',
                             color=BG_DARK, zorder=13,
                             bbox=dict(boxstyle='round,pad=0.3',
                                       fc=NODE_START, ec=ACCENT_3, alpha=0.95))
            elif is_goal:
                self.ax.text(x, y+0.026, 'GOAL ', fontsize=8,
                             ha='center', va='bottom', weight='bold',
                             color='white', zorder=13,
                             bbox=dict(boxstyle='round,pad=0.3',
                                       fc=NODE_GOAL, ec="#7FFFD4", alpha=0.95))

        self.ax.set_xlim(lon_min, lon_max)
        self.ax.set_ylim(lat_min, lat_max)
        self.ax.set_aspect('equal')

        for spine in self.ax.spines.values():
            spine.set_edgecolor(ACCENT)
            spine.set_linewidth(1.5)

        self.ax.tick_params(colors=TEXT_SOFT, labelsize=8)
        self.ax.set_xlabel('Longitude', fontsize=9, color=TEXT_SOFT)
        self.ax.set_ylabel('Latitude',  fontsize=9, color=TEXT_SOFT)
        self.ax.set_title('Alexandria Transportation Network',
                          fontsize=12, weight='bold', color=ACCENT, pad=15)

        # ── Legend — kept exactly as original ──
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor="#FFFFFF", edgecolor='none', label='Other Routes'),
            plt.Line2D([0], [0], color='#00FF88', lw=3,
                       label='Best Route (Lowest Cost)'),
            plt.Line2D([0], [0], marker='o', color='w',
                       markerfacecolor=ACCENT,    markersize=10, label='Start'),
            plt.Line2D([0], [0], marker='o', color='w',
                       markerfacecolor="#0C9244", markersize=10, label='Goal'),
            plt.Line2D([0], [0], marker='o', color='w',
                       markerfacecolor="#6A054F", markersize=8,  label='On Route'),
        ]

        self.ax.legend(handles=legend_elements, loc='upper left',
                       fontsize=7, facecolor=BG_DARK, edgecolor=ACCENT,
                       labelcolor=TEXT_SOFT, framealpha=0.95)

        self.fig.tight_layout(pad=0.5)
        self.canvas.draw()


if __name__ == '__main__':
    root = tk.Tk()
    try:
        root.state('zoomed')
    except Exception:
        root.attributes('-zoomed', True)
    app = AlexApp(root)
    root.mainloop()
