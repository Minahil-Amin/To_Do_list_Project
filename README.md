# 📝 Modern To-Do List Application

A visually stunning, feature-rich, and beginner-friendly **Desktop To-Do List Application** built using **Python** and **Tkinter**. This project is specifically designed to be clean, modular, and extensively documented, making it an excellent resource for beginners learning Python GUI development or as a portfolio project.

---

## 🌟 Features

### Core Features
- **Add Tasks**: Set task description, priority rating, and due date.
- **Toggle Completion**: Click to check off tasks, transforming colors to green with a `[✔]` prefix.
- **Edit Task details**: Double-click any task or click "Edit Selected" to open a modal configuration dialog and update task details.
- **Delete Tasks**: Remove individual items.
- **Clear All**: Reset the entire list with a warning confirmation dialog.

### UX Enhancements
- **Dynamic Gradient Header**: Displays a smooth teal-to-blue gradient background rendering live date and time updating every second.
- **Search & Filtering**: Enter search terms to instantly filter matching tasks from the list view.
- **Live Counters & Statistics**: Real-time display showing Total, Completed, and Pending tasks.
- **Interactive Progress Bar**: Visual loading bar displaying the exact percentage of completed tasks.
- **Light & Dark Mode**: One-click toggle that transitions the application between a light slate and dark blue dashboard theme.
- **Hover Transitions**: Button color styling shifts dynamically when mouse cursor hovers over interaction widgets.
- **Keyboard Shortcuts**: Complete bindings to execute actions rapidly.
- **Auto-Saving**: All tasks are automatically cached to `tasks.json` on exit and when modifications happen.

---

## 🎹 Keyboard Shortcuts

Use these shortcut combinations to navigate the app efficiently:

| Shortcut | Description |
| :--- | :--- |
| `Enter` | Add task (when focus is inside the Task entry box) |
| `Delete` | Delete the currently selected task |
| `Ctrl + E` | Edit the selected task |
| `Ctrl + M` | Toggle completion status of the selected task |
| `Ctrl + D` | Clear all tasks |

---

## 🛠 Technologies Used
- **Language**: Python 3.x
- **GUI Engine**: Tkinter & Ttk (Standard Built-in Python GUI libraries)
- **Data Format**: JSON (JavaScript Object Notation)

---

## 📁 File Structure
```text
TodoApp/
│
├── main.py          # Primary application source code containing UI layout and logic
├── tasks.json       # Local database storing tasks in structured JSON format
├── assets/
│     └── icon.png   # Modern minimalist checklist application icon
└── README.md        # Project documentation
```

---

## 🚀 How to Run

No external package dependencies are required to run this application. You only need Python installed.

1. Ensure you have Python installed (version 3.6 or later). Check your python version:
   ```bash
   python --version
   ```
2. Navigate to the project directory:
   ```bash
   cd "TodoApp"
   ```
3. Execute the python script:
   ```bash
   python main.py
   ```

---

## 🌓 Screenshots & Themes

### Light Theme
- Featuring soft backgrounds, white cards, and vibrant accent colors.

### Dark Theme
- Toggle to change colors to a deep dark blue/slate palette, comfortable for late-night productivity.

---

## 💡 Code Design Concepts

For Python beginners, here are the main architecture highlights of this codebase:
1. **Object-Oriented Programming (OOP)**: Organized using a clean `TodoApp` class. All GUI widgets, variables, and methods are properties of this class (using the `self` prefix), making state management cleaner.
2. **Event-Driven Programming**: GUI buttons trigger callback functions (e.g., `command=self.add_task`). Short actions use Python's `lambda` functions.
3. **Responsive Grid & Pack Managers**: Widgets are aligned cleanly using Tkinter's `grid` for grids (like columns of buttons) and `pack` for stacked frames (like search and statistics).
4. **Task Indices Mapping**: To search/filter tasks without breaking list selection indexing, we use a helper array `self.filtered_indices` which maps the displayed list index directly back to the original index in the tasks list.
5. **Periodic Loops (after)**: Instead of blocking threads with `time.sleep()`, the live clock uses `root.after(1000, self.update_time)`, which schedules a non-blocking check every second.
6. **Persistence (json)**: Python's `json` module translates task list dictionaries into standard strings saved on disk.

---

## 🚀 Future Improvements
Here are some ideas to expand this project:
- Add notifications/reminders when tasks are due.
- Add task grouping/categories (e.g. Work, Personal, Shopping).
- Allow dragging and dropping items to change priority list order.
- Implement sorting options (sort by due date, sort by priority level).
