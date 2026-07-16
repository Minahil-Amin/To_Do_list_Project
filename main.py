"""
📝 Python To-Do List Application
A modern, beginner-friendly GUI To-Do List application built using standard Tkinter.
Features live searching, sorting by priority, due date selection, auto-saving,
dark/light mode, and live statistics.

Designed for learners with clean code and rich, educational comments.
"""

import os
import json
import datetime
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


class TodoApp:
    def __init__(self, root):
        """
        Initializes the To-Do Application window, builds the GUI components,
        sets up key bindings, and loads previous tasks from tasks.json.
        """
        self.root = root
        self.root.title("📝 To-Do List Application")
        
        # --- 1. WINDOW CONFIGURATION & CENTERING ---
        # Define window dimensions
        self.window_width = 700
        self.window_height = 570  # Slightly taller to accommodate form, stats, and spacing
        
        # Center the window on the user's screen
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        center_x = int((screen_width - self.window_width) / 2)
        center_y = int((screen_height - self.window_height) / 2)
        self.root.geometry(f"{self.window_width}x{self.window_height}+{center_x}+{center_y}")
        self.root.resizable(False, False)  # Keep the layout crisp and consistent

        # Set the application icon (assets/icon.png)
        self.load_icon()

        # --- 2. PALETTES & THEME CONFIGURATION ---
        self.dark_mode = False  # Track current theme state (starts in Light Mode)
        
        # Standard Theme (Light Mode): Clean, modern soft slate with teal/blue accents
        self.light_colors = {
            "bg": "#F8FAFC",               # Main window background (slate-50)
            "card_bg": "#FFFFFF",          # Containers & status bar background
            "fg": "#1E293B",               # General text color (slate-800)
            "listbox_bg": "#FFFFFF",       # Listbox background
            "listbox_fg": "#334155",       # Listbox text color (slate-700)
            "select_bg": "#E0F2FE",        # Highlighted list item background (sky-100)
            "select_fg": "#0369A1",        # Highlighted list item text (sky-700)
            "completed_fg": "#0D9488",    # Completed task text color (teal-600)
            "button_bg": "#E2E8F0",        # Default button background (slate-200)
            "button_fg": "#334155",        # Default button text (slate-700)
            "button_bg_hover": "#CBD5E1",  # Default button hover color (slate-300)
            "accent_blue": "#0284C7",      # Blue button (sky-600)
            "accent_blue_hover": "#0369A1",# Blue button hover
            "accent_green": "#10B981",     # Green button (emerald-500)
            "accent_green_hover": "#0D9488",# Green button hover
            "accent_orange": "#F59E0B",    # Amber button (amber-500)
            "accent_orange_hover": "#D97706",# Amber button hover
            "accent_red": "#EF4444",       # Red button (rose-500)
            "accent_red_hover": "#DC2626", # Red button hover
            "border_color": "#E2E8F0",     # Border lines
            "grad_left": "#0D9488",        # Gradient left color (teal)
            "grad_right": "#0284C7"        # Gradient right color (blue)
        }
        
        # Dark Theme: Sleek, high-contrast dark slate
        self.dark_colors = {
            "bg": "#0F172A",               # Main window background (slate-900)
            "card_bg": "#1E293B",          # Containers & status bar background (slate-800)
            "fg": "#F1F5F9",               # General text color (slate-100)
            "listbox_bg": "#1E293B",       # Listbox background
            "listbox_fg": "#E2E8F0",       # Listbox text color (slate-200)
            "select_bg": "#334155",        # Highlighted list item background (slate-700)
            "select_fg": "#38BDF8",        # Highlighted list item text (sky-400)
            "completed_fg": "#34D399",    # Completed task text color (emerald-400)
            "button_bg": "#334155",        # Default button background
            "button_fg": "#E2E8F0",        # Default button text
            "button_bg_hover": "#475569",  # Default button hover color
            "accent_blue": "#38BDF8",      # Sky blue button
            "accent_blue_hover": "#0284C7",# Sky blue button hover
            "accent_green": "#34D399",     # Emerald button
            "accent_green_hover": "#10B981",# Emerald button hover
            "accent_orange": "#FBBF24",    # Light amber button
            "accent_orange_hover": "#F59E0B",# Light amber button hover
            "accent_red": "#F87171",       # Light rose button
            "accent_red_hover": "#EF4444", # Light rose button hover
            "border_color": "#334155",     # Border lines
            "grad_left": "#115E59",        # Gradient left color (dark teal)
            "grad_right": "#075985"        # Gradient right color (dark blue)
        }
        
        # Set active colors pointer
        self.colors = self.light_colors

        # --- 3. DATA PERSISTENCE ---
        self.tasks_file = "tasks.json"
        self.tasks = self.load_tasks()  # List of dictionaries: {"text": str, "completed": bool, "priority": str, "due_date": str}
        self.filtered_indices = []      # Maps listbox item index to self.tasks index when search is active

        # --- 4. BUILD THE USER INTERFACE ---
        self.setup_ttk_styles()
        self.create_widgets()
        
        # Apply initial theme colors
        self.apply_theme()
        
        # Start time loop and render tasks
        self.update_time()
        self.update_task_listbox()

        # --- 5. KEYBOARD SHORTCUTS ---
        self.setup_shortcuts()

        # Connect cleanup handler for automatic saving on window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def load_icon(self):
        """
        Attempts to load assets/icon.png as the window icon.
        Fails silently to avoid crashes if the icon is not generated yet.
        """
        try:
            icon_path = os.path.join("assets", "icon.png")
            if os.path.exists(icon_path):
                self.icon_image = tk.PhotoImage(file=icon_path)
                self.root.iconphoto(False, self.icon_image)
        except Exception as e:
            print(f"Icon loading skipped: {e}")

    def load_tasks(self):
        """
        Reads and parses tasks from tasks.json.
        Returns an empty list if the file is missing or corrupted.
        """
        if os.path.exists(self.tasks_file):
            try:
                with open(self.tasks_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Could not load tasks, creating new list. Error: {e}")
                return []
        return []

    def save_tasks(self):
        """
        Saves the current self.tasks list to tasks.json in a formatted JSON structure.
        """
        try:
            with open(self.tasks_file, "w", encoding="utf-8") as f:
                json.dump(self.tasks, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def setup_ttk_styles(self):
        """
        Configures TTK theme styles.
        Standard Tkinter uses 'ttk' for modern widgets like Combobox and Progressbar.
        We set the theme to 'clam' to allow modifying background and border styling.
        """
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # Combobox style overrides
        self.style.configure("TCombobox", 
                             arrowcolor="#FFFFFF",
                             relief="flat",
                             borderwidth=1)
        
        # Progressbar style overrides
        self.style.configure("Custom.Horizontal.TProgressbar", 
                             thickness=10, 
                             borderwidth=0, 
                             relief="flat")

    def create_widgets(self):
        """
        Creates all widget frames and sub-elements in the application layout.
        Uses standard pack and grid managers.
        """
        # =====================================================================
        # TOP HEADER: Canvas with horizontal color gradient, titles, and live time
        # =====================================================================
        self.header_canvas = tk.Canvas(self.root, height=90, highlightthickness=0)
        self.header_canvas.pack(fill="x", side="top")
        
        # Redraw gradient automatically if window/canvas size changes
        self.header_canvas.bind("<Configure>", lambda e: self.draw_gradient())
        
        # Create text elements directly on canvas for smooth transparency rendering
        self.header_title = self.header_canvas.create_text(
            20, 30, anchor="w", text="📝 To-Do List", 
            font=("Segoe UI", 22, "bold"), fill="#FFFFFF"
        )
        self.header_subtitle = self.header_canvas.create_text(
            20, 62, anchor="w", text="Stay organized and productive.", 
            font=("Segoe UI", 10, "italic"), fill="#E0F2FE"
        )
        self.header_time = self.header_canvas.create_text(
            680, 45, anchor="e", text="", 
            font=("Segoe UI", 11), fill="#FFFFFF", justify="right"
        )

        # =====================================================================
        # MAIN LAYOUT CONTAINER
        # =====================================================================
        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill="both", expand=True, padx=20, pady=10)

        # =====================================================================
        # SECTION 1: SEARCH & FILTER
        # =====================================================================
        self.search_frame = tk.Frame(self.main_container)
        self.search_frame.pack(fill="x", pady=(0, 10))
        
        self.search_label = tk.Label(self.search_frame, text="🔍 Search Tasks:", font=("Segoe UI", 10, "bold"))
        self.search_label.pack(side="left", padx=(0, 10))
        
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.update_task_listbox())
        self.search_entry = tk.Entry(
            self.search_frame, textvariable=self.search_var, 
            font=("Segoe UI", 10), relief="groove", bd=1
        )
        self.search_entry.pack(side="left", fill="x", expand=True)

        # =====================================================================
        # SECTION 2: TASK INPUT FORM
        # =====================================================================
        self.form_frame = tk.Frame(self.main_container, bd=1, relief="flat")
        self.form_frame.pack(fill="x", pady=(0, 15))
        
        # Grid Configuration for Input Fields
        self.form_frame.columnconfigure(1, weight=3) # Task Entry takes most space
        self.form_frame.columnconfigure(3, weight=1) # Priority gets some space
        self.form_frame.columnconfigure(5, weight=1) # Due date gets some space

        # Task Name
        self.task_label = tk.Label(self.form_frame, text="Task:", font=("Segoe UI", 9, "bold"))
        self.task_label.grid(row=0, column=0, sticky="w", padx=(0, 5), pady=10)
        self.task_entry = tk.Entry(self.form_frame, font=("Segoe UI", 10), relief="groove", bd=1)
        self.task_entry.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=10)
        
        # Task Priority
        self.priority_label = tk.Label(self.form_frame, text="Priority:", font=("Segoe UI", 9, "bold"))
        self.priority_label.grid(row=0, column=2, sticky="w", padx=(0, 5), pady=10)
        
        self.priority_var = tk.StringVar(value="🟡 Medium")
        self.priority_combo = ttk.Combobox(
            self.form_frame, textvariable=self.priority_var, 
            values=["🔴 High", "🟡 Medium", "🟢 Low"], state="readonly", width=10
        )
        self.priority_combo.grid(row=0, column=3, sticky="ew", padx=(0, 10), pady=10)

        # Due Date
        self.due_label = tk.Label(self.form_frame, text="Due Date:", font=("Segoe UI", 9, "bold"))
        self.due_label.grid(row=0, column=4, sticky="w", padx=(0, 5), pady=10)
        
        self.due_entry = tk.Entry(self.form_frame, font=("Segoe UI", 10), relief="groove", bd=1, width=12)
        self.due_entry.grid(row=0, column=5, sticky="ew", pady=10)
        # Prefill due date with today's date
        self.due_entry.insert(0, datetime.date.today().strftime("%Y-%m-%d"))

        # =====================================================================
        # SECTION 3: LISTBOX & QUICK BUTTONS LAYOUT
        # =====================================================================
        self.list_btn_frame = tk.Frame(self.main_container)
        self.list_btn_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Grid columns: Column 0 (Tasks list, width 75%), Column 1 (Control buttons, width 25%)
        self.list_btn_frame.columnconfigure(0, weight=3)
        self.list_btn_frame.columnconfigure(1, weight=1)
        self.list_btn_frame.rowconfigure(0, weight=1)

        # Listbox Container Frame
        self.list_container = tk.Frame(self.list_btn_frame)
        self.list_container.grid(row=0, column=0, sticky="nsew", padx=(0, 15))

        # Main Scrollable Listbox
        # exportselection=False prevents selection clearing when clicking buttons
        self.listbox = tk.Listbox(
            self.list_container, bd=0, highlightthickness=0, 
            font=("Segoe UI", 11), selectmode=tk.SINGLE, exportselection=False
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        
        # Connect Double Click to Quick Edit Shortcut
        self.listbox.bind("<Double-Button-1>", lambda e: self.edit_task())

        # Styled scrollbar
        self.scrollbar = ttk.Scrollbar(self.list_container, orient="vertical", command=self.listbox.yview)
        self.scrollbar.pack(side="right", fill="y")
        self.listbox.config(yscrollcommand=self.scrollbar.set)

        # Control Buttons Container (Right Column)
        self.btn_container = tk.Frame(self.list_btn_frame)
        self.btn_container.grid(row=0, column=1, sticky="nswe")
        
        # Action Buttons configuration
        self.add_btn = tk.Button(
            self.btn_container, text="➕ Add Task", command=self.add_task,
            font=("Segoe UI", 9, "bold"), relief="flat", height=2, cursor="hand2"
        )
        self.add_btn.pack(fill="x", pady=(0, 6))

        self.complete_btn = tk.Button(
            self.btn_container, text="✔ Mark Completed", command=self.mark_completed,
            font=("Segoe UI", 9, "bold"), relief="flat", height=2, cursor="hand2"
        )
        self.complete_btn.pack(fill="x", pady=6)

        self.edit_btn = tk.Button(
            self.btn_container, text="✏ Edit Selected", command=self.edit_task,
            font=("Segoe UI", 9, "bold"), relief="flat", height=2, cursor="hand2"
        )
        self.edit_btn.pack(fill="x", pady=6)

        self.delete_btn = tk.Button(
            self.btn_container, text="❌ Delete Selected", command=self.delete_task,
            font=("Segoe UI", 9, "bold"), relief="flat", height=2, cursor="hand2"
        )
        self.delete_btn.pack(fill="x", pady=6)

        self.clear_btn = tk.Button(
            self.btn_container, text="🗑 Clear All", command=self.clear_all,
            font=("Segoe UI", 9, "bold"), relief="flat", height=2, cursor="hand2"
        )
        self.clear_btn.pack(fill="x", pady=(6, 0))

        # =====================================================================
        # SECTION 4: STATISTICS & PROGRESS & THEME TOGGLE
        # =====================================================================
        self.stats_frame = tk.Frame(self.main_container)
        self.stats_frame.pack(fill="x", pady=5)
        
        # Labels showing counters
        self.stats_total_var = tk.StringVar(value="Total: 0")
        self.total_label = tk.Label(self.stats_frame, textvariable=self.stats_total_var, font=("Segoe UI", 9, "bold"))
        self.total_label.pack(side="left", padx=(0, 15))

        self.stats_completed_var = tk.StringVar(value="Completed: 0")
        self.completed_label = tk.Label(self.stats_frame, textvariable=self.stats_completed_var, font=("Segoe UI", 9, "bold"))
        self.completed_label.pack(side="left", padx=15)

        self.stats_pending_var = tk.StringVar(value="Pending: 0")
        self.pending_label = tk.Label(self.stats_frame, textvariable=self.stats_pending_var, font=("Segoe UI", 9, "bold"))
        self.pending_label.pack(side="left", padx=15)

        # Progress bar
        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(
            self.stats_frame, variable=self.progress_var, maximum=100, 
            mode="determinate", style="Custom.Horizontal.TProgressbar", length=150
        )
        self.progress_bar.pack(side="left", padx=15, fill="x", expand=True)

        # Theme toggle (Light/Dark Mode)
        self.theme_btn = tk.Button(
            self.stats_frame, text="🌓 Dark Mode", command=self.toggle_theme,
            font=("Segoe UI", 8, "bold"), relief="flat", bg="#64748B", fg="#FFFFFF",
            padx=10, cursor="hand2"
        )
        self.theme_btn.pack(side="right")
        self.bind_hover(self.theme_btn, "button_bg")

        # =====================================================================
        # SECTION 5: BOTTOM STATUS BAR
        # =====================================================================
        self.status_var = tk.StringVar(value=" Status: Ready")
        self.status_bar = tk.Label(
            self.root, textvariable=self.status_var, font=("Segoe UI", 9), 
            anchor="w", bd=1, relief="flat", height=2
        )
        self.status_bar.pack(fill="x", side="bottom")

    # =========================================================================
    # CORE INTERACTION LOGIC
    # =========================================================================
    def add_task(self):
        """
        Adds a new task to the list after validation.
        """
        task_text = self.task_entry.get().strip()
        
        # Validation: check for empty field
        if not task_text:
            messagebox.showwarning("Validation Error", "Task text cannot be empty!")
            self.set_status("Task Addition Failed (Empty Task)")
            return
            
        due_val = self.due_entry.get().strip()
        
        # Validation: check if due date matches YYYY-MM-DD
        if due_val:
            try:
                datetime.datetime.strptime(due_val, "%Y-%m-%d")
            except ValueError:
                messagebox.showwarning("Validation Error", "Due Date must be in YYYY-MM-DD format!")
                self.set_status("Task Addition Failed (Invalid Date Format)")
                return

        # Map display priority back to raw string
        priority_map = {
            "🔴 High": "High",
            "🟡 Medium": "Medium",
            "🟢 Low": "Low"
        }
        priority = priority_map.get(self.priority_combo.get(), "Medium")

        # Create task structure
        new_task = {
            "text": task_text,
            "completed": False,
            "priority": priority,
            "due_date": due_val
        }

        # Add to local list and save to tasks.json
        self.tasks.append(new_task)
        self.save_tasks()

        # Reset form fields
        self.task_entry.delete(0, tk.END)
        self.due_entry.delete(0, tk.END)
        self.due_entry.insert(0, datetime.date.today().strftime("%Y-%m-%d"))

        # Re-render list and set status message
        self.update_task_listbox()
        self.set_status("Task Added")

    def mark_completed(self):
        """
        Toggles the completed state of the selected task.
        """
        try:
            # Get selection index
            selected_idx = self.listbox.curselection()[0]
            # Map selected filtered index back to the real index in self.tasks list
            original_idx = self.filtered_indices[selected_idx]
            task = self.tasks[original_idx]
            
            # Toggle state
            task["completed"] = not task["completed"]
            
            # Update status message
            status_msg = "Task Completed" if task["completed"] else "Task Marked Pending"
            self.set_status(status_msg)
            
            # Save data and refresh GUI
            self.save_tasks()
            self.update_task_listbox()
            
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to mark completed.")
            self.set_status("Completion Failed (No Task Selected)")

    def edit_task(self):
        """
        Opens a beautiful pop-up Modal dialog to edit details of the selected task.
        """
        try:
            selected_idx = self.listbox.curselection()[0]
            original_idx = self.filtered_indices[selected_idx]
            task = self.tasks[original_idx]
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to edit.")
            self.set_status("Edit Failed (No Task Selected)")
            return

        # Setup Modal Toplevel Dialog
        edit_win = tk.Toplevel(self.root)
        edit_win.title("✏ Edit Task")
        edit_win.geometry("400x300")
        edit_win.resizable(False, False)
        
        # Center dialog relative to main window coordinates
        parent_x = self.root.winfo_x()
        parent_y = self.root.winfo_y()
        parent_w = self.root.winfo_width()
        parent_h = self.root.winfo_height()
        dialog_x = parent_x + (parent_w - 400) // 2
        dialog_y = parent_y + (parent_h - 300) // 2
        edit_win.geometry(f"400x300+{dialog_x}+{dialog_y}")

        # Set modal settings: grabs all events to prevent interacting with main window
        edit_win.transient(self.root)
        edit_win.grab_set()
        edit_win.config(bg=self.colors["bg"])

        # Title Header in Dialog
        dialog_header = tk.Label(
            edit_win, text="✏ Edit Task Details", 
            font=("Segoe UI", 13, "bold"), bg=self.colors["bg"], fg=self.colors["fg"], pady=15
        )
        dialog_header.pack(fill="x")

        # Container Frame
        form_frame = tk.Frame(edit_win, bg=self.colors["bg"], padx=20)
        form_frame.pack(fill="both", expand=True)
        form_frame.columnconfigure(1, weight=1)

        # 1. Edit Description
        tk.Label(form_frame, text="Task Description:", font=("Segoe UI", 9, "bold"), bg=self.colors["bg"], fg=self.colors["fg"]).grid(row=0, column=0, sticky="w", pady=8)
        edit_task_entry = tk.Entry(form_frame, font=("Segoe UI", 10), bg=self.colors["listbox_bg"], fg=self.colors["listbox_fg"], insertbackground=self.colors["fg"], relief="groove")
        edit_task_entry.grid(row=0, column=1, sticky="ew", pady=8)
        edit_task_entry.insert(0, task["text"])
        edit_task_entry.focus_set()

        # 2. Edit Priority
        tk.Label(form_frame, text="Priority:", font=("Segoe UI", 9, "bold"), bg=self.colors["bg"], fg=self.colors["fg"]).grid(row=1, column=0, sticky="w", pady=8)
        priority_var = tk.StringVar(value=f"{'🔴 High' if task['priority'] == 'High' else '🟡 Medium' if task['priority'] == 'Medium' else '🟢 Low'}")
        edit_priority_combo = ttk.Combobox(form_frame, textvariable=priority_var, values=["🔴 High", "🟡 Medium", "🟢 Low"], state="readonly")
        edit_priority_combo.grid(row=1, column=1, sticky="ew", pady=8)

        # 3. Edit Due Date
        tk.Label(form_frame, text="Due Date (YYYY-MM-DD):", font=("Segoe UI", 9, "bold"), bg=self.colors["bg"], fg=self.colors["fg"]).grid(row=2, column=0, sticky="w", pady=8)
        edit_due_entry = tk.Entry(form_frame, font=("Segoe UI", 10), bg=self.colors["listbox_bg"], fg=self.colors["listbox_fg"], insertbackground=self.colors["fg"], relief="groove")
        edit_due_entry.grid(row=2, column=1, sticky="ew", pady=8)
        edit_due_entry.insert(0, task.get("due_date", ""))

        # Bottom Buttons
        btn_frame = tk.Frame(edit_win, bg=self.colors["bg"], pady=15)
        btn_frame.pack(fill="x")

        def save_changes():
            """
            Validates edit inputs and commits changes.
            """
            new_text = edit_task_entry.get().strip()
            if not new_text:
                messagebox.showwarning("Validation Error", "Task text cannot be empty!", parent=edit_win)
                return
                
            new_due = edit_due_entry.get().strip()
            if new_due:
                try:
                    datetime.datetime.strptime(new_due, "%Y-%m-%d")
                except ValueError:
                    messagebox.showwarning("Validation Error", "Due Date must be in YYYY-MM-DD format!", parent=edit_win)
                    return

            # Apply modifications
            task["text"] = new_text
            task["priority"] = {"🔴 High": "High", "🟡 Medium": "Medium", "🟢 Low": "Low"}[priority_var.get()]
            task["due_date"] = new_due

            self.save_tasks()
            self.update_task_listbox()
            self.set_status("Task Updated")
            edit_win.destroy()

        save_btn = tk.Button(
            btn_frame, text="💾 Save", command=save_changes, 
            bg=self.colors["accent_green"], fg="#FFFFFF", font=("Segoe UI", 9, "bold"), 
            relief="flat", width=10, cursor="hand2"
        )
        save_btn.pack(side="right", padx=(10, 20))
        self.bind_hover(save_btn, "accent_green")

        cancel_btn = tk.Button(
            btn_frame, text="Cancel", command=edit_win.destroy, 
            bg=self.colors["button_bg"], fg=self.colors["button_fg"], font=("Segoe UI", 9, "bold"), 
            relief="flat", width=10, cursor="hand2"
        )
        cancel_btn.pack(side="right")
        self.bind_hover(cancel_btn, "button_bg")

    def delete_task(self):
        """
        Removes the selected task from the application.
        """
        try:
            selected_idx = self.listbox.curselection()[0]
            original_idx = self.filtered_indices[selected_idx]
            
            # Remove task from database list
            del self.tasks[original_idx]
            self.save_tasks()
            
            # Refresh listbox UI
            self.update_task_listbox()
            self.set_status("Task Deleted")
            
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")
            self.set_status("Delete Failed (No Task Selected)")

    def clear_all(self):
        """
        Asks confirmation, then removes all tasks.
        """
        if not self.tasks:
            messagebox.showinfo("Info", "There are no tasks to clear.")
            return

        confirm = messagebox.askyesno(
            "Confirm Clear All", 
            "⚠️ Are you sure you want to delete all tasks? This cannot be undone."
        )
        if confirm:
            self.tasks.clear()
            self.save_tasks()
            self.update_task_listbox()
            self.set_status("All Tasks Cleared")

    # =========================================================================
    # RENDER & THEME HELPER METHODS
    # =========================================================================
    def update_task_listbox(self):
        """
        Clears listbox items, queries the search filter, and formats/inserts tasks
        into the Listbox. Colors completed tasks differently.
        """
        self.listbox.delete(0, tk.END)
        self.filtered_indices = []
        
        # Get query string
        query = self.search_var.get().lower()

        # Populate tasks that match query
        for original_index, task in enumerate(self.tasks):
            if query in task["text"].lower():
                # Construct display formatting
                status_box = "[✔]" if task["completed"] else "[ ]"
                priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(task["priority"], "🟢")
                due_info = f" | 📅 Due: {task['due_date']}" if task.get("due_date") else ""
                
                display_string = f"{status_box}  {task['text']}  ({priority_emoji} {task['priority']}{due_info})"
                
                # Insert string
                self.listbox.insert(tk.END, display_string)
                
                # Keep index reference map
                self.filtered_indices.append(original_index)
                
                # Apply completed styling to individual listbox items
                item_listbox_index = self.listbox.size() - 1
                if task["completed"]:
                    self.listbox.itemconfig(item_listbox_index, fg=self.colors["completed_fg"])
                else:
                    self.listbox.itemconfig(item_listbox_index, fg=self.colors["listbox_fg"])
                    
        self.update_statistics()

    def update_statistics(self):
        """
        Recalculates counts and updates stats indicators and the progress bar.
        """
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t["completed"])
        pending = total - completed

        # Set string values
        self.stats_total_var.set(f"Total: {total}")
        self.stats_completed_var.set(f"Completed: {completed}")
        self.stats_pending_var.set(f"Pending: {pending}")

        # Compute percentage for progress bar
        if total > 0:
            percentage = (completed / total) * 100
        else:
            percentage = 0
        self.progress_var.set(percentage)

    def draw_gradient(self):
        """
        Renders a beautiful horizontal background color gradient across the header Canvas.
        Fills from teal (grad_left) to blue (grad_right).
        """
        # Clear previous tags to avoid memory leakage
        self.header_canvas.delete("gradient")
        
        width = self.header_canvas.winfo_width()
        height = self.header_canvas.winfo_height()
        
        # Safe fallback measurements
        if width <= 1:
            width = self.window_width
        if height <= 1:
            height = 90
            
        color1 = self.colors["grad_left"]
        color2 = self.colors["grad_right"]

        # Parse hexadecimal strings to integer color tuples (0-65535 scale)
        r1, g1, b1 = self.header_canvas.winfo_rgb(color1)
        r2, g2, b2 = self.header_canvas.winfo_rgb(color2)
        
        # Scale to standard 8-bit range (0-255)
        r1, g1, b1 = r1 // 256, g1 // 256, b1 // 256
        r2, g2, b2 = r2 // 256, g2 // 256, b2 // 256

        # Draw line per column to construct gradient
        for i in range(width):
            ratio = i / width
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            color = f"#{r:02x}{g:02x}{b:02x}"
            self.header_canvas.create_line(i, 0, i, height, fill=color, tags="gradient")
            
        # Ensure canvas texts are pushed back on top of gradient backgrounds
        self.header_canvas.tag_lower("gradient")

    def toggle_theme(self):
        """
        Switches between Light and Dark mode.
        """
        self.dark_mode = not self.dark_mode
        self.colors = self.dark_colors if self.dark_mode else self.light_colors
        
        # Update Toggle Button text
        theme_text = "☀️ Light Mode" if self.dark_mode else "🌓 Dark Mode"
        self.theme_btn.config(text=theme_text)
        
        self.apply_theme()
        self.set_status("Theme Toggled")

    def apply_theme(self):
        """
        Recursively applies background and text colors to styled widgets in GUI.
        """
        colors = self.colors
        
        # Main frames
        self.root.config(bg=colors["bg"])
        self.main_container.config(bg=colors["bg"])
        self.search_frame.config(bg=colors["bg"])
        self.form_frame.config(bg=colors["bg"])
        self.list_btn_frame.config(bg=colors["bg"])
        self.list_container.config(bg=colors["bg"])
        self.btn_container.config(bg=colors["bg"])
        self.stats_frame.config(bg=colors["bg"])
        self.status_bar.config(bg=colors["card_bg"], fg=colors["listbox_fg"])

        # Label styling
        self.search_label.config(bg=colors["bg"], fg=colors["fg"])
        self.task_label.config(bg=colors["bg"], fg=colors["fg"])
        self.priority_label.config(bg=colors["bg"], fg=colors["fg"])
        self.due_label.config(bg=colors["bg"], fg=colors["fg"])
        self.total_label.config(bg=colors["bg"], fg=colors["fg"])
        self.completed_label.config(bg=colors["bg"], fg=colors["fg"])
        self.pending_label.config(bg=colors["bg"], fg=colors["fg"])

        # Entry fields
        entry_config = {
            "bg": colors["listbox_bg"], 
            "fg": colors["listbox_fg"], 
            "insertbackground": colors["fg"], # Caret cursor color
            "highlightbackground": colors["border_color"],
            "highlightcolor": colors["accent_blue"]
        }
        self.search_entry.config(**entry_config)
        self.task_entry.config(**entry_config)
        self.due_entry.config(**entry_config)

        # Listbox styling
        self.listbox.config(
            bg=colors["listbox_bg"], fg=colors["listbox_fg"],
            selectbackground=colors["select_bg"], selectforeground=colors["select_fg"]
        )

        # Buttons (Action specific static colors, hover bindings update on enter/leave)
        self.add_btn.config(bg=colors["accent_blue"], fg="#FFFFFF", activebackground=colors["accent_blue_hover"])
        self.complete_btn.config(bg=colors["accent_green"], fg="#FFFFFF", activebackground=colors["accent_green_hover"])
        self.edit_btn.config(bg=colors["accent_orange"], fg="#FFFFFF", activebackground=colors["accent_orange_hover"])
        self.delete_btn.config(bg=colors["accent_red"], fg="#FFFFFF", activebackground=colors["accent_red_hover"])
        
        # Clear button and theme toggle are standard colors
        self.clear_btn.config(bg=colors["button_bg"], fg=colors["button_fg"], activebackground=colors["button_bg_hover"])
        self.theme_btn.config(bg=colors["button_bg"], fg=colors["button_fg"], activebackground=colors["button_bg_hover"])

        # Redraw top canvas
        self.draw_gradient()

        # Update style maps for combobox and progress bar
        self.style.configure(
            "TCombobox", 
            fieldbackground=colors["listbox_bg"], 
            background=colors["button_bg"], 
            foreground=colors["listbox_fg"]
        )
        self.style.configure(
            "Custom.Horizontal.TProgressbar", 
            troughcolor=colors["listbox_bg"], 
            background=colors["accent_green"]
        )

        # Refresh Listbox text entries to reflect theme colors
        self.update_task_listbox()

    def bind_hover(self, button, color_key):
        """
        Binds Enter & Leave event handlers to mimic CSS hover transitions on flat buttons.
        Resolves hover values dynamically from active theme configurations.
        """
        def on_enter(e):
            hover_col = self.colors.get(f"{color_key}_hover", self.colors[color_key])
            button.config(bg=hover_col)

        def on_leave(e):
            button.config(bg=self.colors[color_key])

        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def set_status(self, message):
        """
        Sets a new status message. Resets to 'Ready' automatically after 3 seconds.
        """
        self.status_var.set(f" Status: {message}")
        
        # Cancel current pending reset callback if user adds/completes tasks rapidly
        if hasattr(self, "_status_reset_id"):
            self.root.after_cancel(self._status_reset_id)
            
        # Queue reset callback
        if message != "Ready":
            self._status_reset_id = self.root.after(3000, lambda: self.status_var.set(" Status: Ready"))

    def update_time(self):
        """
        Updates the header clock format once every second.
        """
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        time_str = now.strftime("%I:%M:%S %p")
        
        # Configure text on Canvas item
        self.header_canvas.itemconfig(self.header_time, text=f"{date_str}\n{time_str}")
        
        # Queue loop after 1000ms
        self.root.after(1000, self.update_time)

    # =========================================================================
    # SHORTCUT KEYBINDING MAPPING HANDLERS
    # =========================================================================
    def setup_shortcuts(self):
        """
        Binds keystrokes globally to keyboard shortcuts.
        """
        self.root.bind("<Return>", self.shortcut_add_task)
        self.root.bind("<Delete>", self.shortcut_delete_task)
        
        # Add both lower and uppercase for case-sensitivity safe execution
        self.root.bind("<Control-d>", self.shortcut_clear_all)
        self.root.bind("<Control-D>", self.shortcut_clear_all)
        self.root.bind("<Control-e>", self.shortcut_edit_task)
        self.root.bind("<Control-E>", self.shortcut_edit_task)
        self.root.bind("<Control-m>", self.shortcut_mark_completed)
        self.root.bind("<Control-M>", self.shortcut_mark_completed)

        # Call hover binder for control buttons on creation
        self.bind_hover(self.add_btn, "accent_blue")
        self.bind_hover(self.complete_btn, "accent_green")
        self.bind_hover(self.edit_btn, "accent_orange")
        self.bind_hover(self.delete_btn, "accent_red")
        self.bind_hover(self.clear_btn, "button_bg")

    def shortcut_add_task(self, event):
        """
        Shortcuts add task: checks if focus is active on the task description field.
        This prevents adding empty tasks when typing searches.
        """
        if self.root.focus_get() == self.task_entry:
            self.add_task()

    def shortcut_delete_task(self, event):
        """
        Triggers delete action.
        """
        self.delete_task()

    def shortcut_clear_all(self, event):
        """
        Triggers clear all action.
        """
        self.clear_all()

    def shortcut_edit_task(self, event):
        """
        Triggers edit task details dialog.
        """
        self.edit_task()

    def shortcut_mark_completed(self, event):
        """
        Triggers completion state check.
        """
        self.mark_completed()

    # =========================================================================
    # CLOSING & CLEANUP
    # =========================================================================
    def on_close(self):
        """
        Saves all tasks data automatically on WM exit to ensure integrity.
        """
        self.save_tasks()
        self.root.destroy()


# --- START APPLICATION RUNNER ---
if __name__ == "__main__":
    # Create the root Tkinter application object
    root = tk.Tk()
    
    # Initialize our application structure class
    app = TodoApp(root)
    
    # Start the Tkinter GUI main event loop
    root.mainloop()
