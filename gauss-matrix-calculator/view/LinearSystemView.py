import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

class LinearSystemView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gauss-Jordan Method")
        self.width = 955
        self.height = 600
        self.root.resizable(False, False)
        
        # ===== COLOR PALETTE =====
        self.colors = {
            'primary': "#303F4E",
            'secondary': '#3498DB',
            'accent': "#C05858",
            'success': "#54A05C",
            'bg_light': "#B5B8BB",
            'bg_dark': "#326497",
            'text_dark': '#2C3E50',
            'text_light': '#FFFFFF',
            'input_bg': '#FFFFFF',
            'border': '#BDC3C7'
        }
        
        self.root.configure(bg=self.colors['bg_light'])
        
        self.entry_widgets = []
        self.rows_var = tk.IntVar(value=2)
        self.cols_var = tk.IntVar(value=2)
        
        self._create_widgets()
        self._center_window()
        
    def _center_window(self):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - self.width) // 2
        y = (screen_height - self.height) // 2
        self.root.geometry(f'{self.width}x{self.height}+{x}+{y}')
        
    def _create_widgets(self):

        # ===== HEADER =====
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], width=945, height=70)
        header_frame.place(x=5, y=5)
        
        title = tk.Label(
            header_frame,
            text="Linear System Solver",
            font=("Segoe UI", 18, "bold"),
            bg=self.colors['primary'],
            fg=self.colors['text_light']
        )
        title.place(x=472, y=20, anchor="center")
        
        subtitle = tk.Label(
            header_frame,
            text="Gauss-Jordan Method",
            font=("Segoe UI", 14),
            bg=self.colors['primary'],
            fg=self.colors['bg_light']
        )
        subtitle.place(x=472, y=50, anchor="center")

        # ===== MATRIX CONFIGURATION =====
        config_frame = tk.LabelFrame(
            self.root,
            text=" Matrix Configuration ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            relief="solid",
            borderwidth=1,
            width=510,
            height=120
        )
        config_frame.place(x=20, y=100)

        tk.Label(
            config_frame,
            text="Number of equations:",
            font=("Segoe UI", 10),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark']
        ).place(x=10, y=20)

        rows_spinbox = tk.Spinbox(
            config_frame,
            from_=2,
            to=5,
            textvariable=self.rows_var,
            width=4,
            font=("Segoe UI", 10),
            justify="center",
            relief="solid",
            borderwidth=1
        )
        rows_spinbox.place(x=170, y=20)

        tk.Label(
            config_frame,
            text="Number of unknowns:",
            font=("Segoe UI", 10),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark']
        ).place(x=220, y=20)

        cols_spinbox = tk.Spinbox(
            config_frame,
            from_=2,
            to=5,
            textvariable=self.cols_var,
            width=4,
            font=("Segoe UI", 10),
            justify="center",
            relief="solid",
            borderwidth=1
        )
        cols_spinbox.place(x=380, y=20)

        self.generate_button = tk.Button(
            config_frame,
            text="Generate Matrix",
            font=("Segoe UI", 9, "bold"),
            bg=self.colors['secondary'],
            fg=self.colors['text_light'],
            relief="flat",
            cursor="hand2",
            width=15,
            height=2
        )
        self.generate_button.place(x=350, y=55)

        # ===== MATRIX INPUT =====
        self.matrix_frame = tk.LabelFrame(
            self.root,
            text=" Augmented Matrix [A|b] ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            relief="solid",
            borderwidth=1,
            width=510,
            height=350
        )
        self.matrix_frame.place(x=20, y=240)

        self.canvas = tk.Canvas(
            self.matrix_frame,
            bg=self.colors['input_bg'],
            highlightthickness=0,
            width=490,
            height=280
        )
        self.canvas.place(x=10, y=10)

        self.scrollable_frame = tk.Frame(self.canvas, bg=self.colors['input_bg'])
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        # ===== BUTTONS =====
        self.reset_button = tk.Button(
            self.root,
            text="Clear",
            font=("Segoe UI", 11),
            bg=self.colors['bg_dark'],
            fg=self.colors['text_light'],
            relief="flat",
            cursor="hand2",
            width=14,
            height=1
        )
        self.reset_button.place(x=50, y=540)
        self.reset_button.config(command=self.clear_all)

        self.solve_button = tk.Button(
            self.root,
            text="Solve System",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['success'],
            fg=self.colors['text_light'],
            relief="flat",
            cursor="hand2",
            width=14,
            height=1
        )
        self.solve_button.place(x=210, y=540)

        self.exit_button = tk.Button(
            self.root,
            text="Exit",
            font=("Segoe UI", 11),
            bg=self.colors['accent'],
            fg=self.colors['text_light'],
            relief="flat",
            cursor="hand2",
            width=14,
            height=1
        )
        self.exit_button.place(x=380, y=540)
        self.exit_button.config(command=self.root.destroy)

        # ===== OUTPUT PANEL =====
        output_frame = tk.LabelFrame(
            self.root,
            text=" Method Steps ",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            relief="solid",
            borderwidth=1,
            width=380,
            height=490
        )
        output_frame.place(x=555, y=100)

        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            width=48,
            height=32,
            font=("Consolas", 9),
            bg=self.colors['input_bg'],
            fg=self.colors['text_dark'],
            relief="flat",
            padx=10,
            pady=4,
            wrap="word"
        )
        self.output_text.place(x=5, y=5)

        self._generate_matrix_inputs()

    # ===== MATRIX INPUT GENERATION =====
    def _generate_matrix_inputs(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.entry_widgets.clear()
        
        rows = self.rows_var.get()
        cols = self.cols_var.get()
        
        tk.Label(
            self.scrollable_frame,
            text=f"System of {rows} equations with {cols} unknowns",
            font=("Segoe UI", 10, "italic"),
            bg=self.colors['input_bg'],
            fg=self.colors['secondary']
        ).place(x=10, y=10)

        row_y = 60
        spacing = 65

        for i in range(rows):
            row_entries = []
            current_y = row_y + (i * 35)
            
            tk.Label(
                self.scrollable_frame,
                text=f"Eq{i+1}",
                font=("Segoe UI", 9, "bold"),
                bg=self.colors['input_bg'],
                fg=self.colors['text_dark']
            ).place(x=10, y=current_y)

            for j in range(cols + 1):
                entry = tk.Entry(
                    self.scrollable_frame,
                    width=8,
                    font=("Consolas", 10),
                    justify="center",
                    relief="solid",
                    borderwidth=1,
                    bg=self.colors['input_bg']
                )
                entry.place(x=60 + (j * spacing), y=current_y)
                entry.insert(0, "0")
                row_entries.append(entry)

            self.entry_widgets.append(row_entries)

    # ===== SUPPORT METHODS =====
    def get_matrix_from_entries(self):
        matrix = []
        for row_entries in self.entry_widgets:
            row = []
            for entry in row_entries:
                value = entry.get().strip()
                if value == "":
                    row.append(0.0)
                else:
                    try:
                        row.append(float(value))
                    except ValueError:
                        raise ValueError(
                            f"Invalid value: '{value}'. Please enter numbers only."
                        )
            matrix.append(row)
        return matrix

    def show_output(self, text):
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)

    def clear_all(self):
        for row_entries in self.entry_widgets:
            for entry in row_entries:
                entry.delete(0, tk.END)
                entry.insert(0, "0")
        self.output_text.delete("1.0", tk.END)

    def show_error(self, message):
        messagebox.showerror("Error", message)

    def show_info(self, message):
        messagebox.showinfo("Information", message)