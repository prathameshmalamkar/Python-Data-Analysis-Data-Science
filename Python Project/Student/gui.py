import tkinter as tk
from tkinter import ttk, messagebox
from student import Student


class StudentManagementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("820x520")
        self.root.minsize(760, 480)
        self.root.configure(bg="#f4f6f9")

        Student.load()

        self.setup_styles()
        self.create_widgets()
        self.refresh_table()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#ffffff",
            foreground="#222222",
            rowheight=28,
            fieldbackground="#ffffff",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#2c3e50",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Treeview", background=[("selected", "#3498db")])

    def create_widgets(self):
        # Header Banner
        header = tk.Label(
            self.root,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Segoe UI", 16, "bold"),
            bg="#2c3e50",
            fg="#ffffff",
            pady=12,
        )
        header.pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg="#f4f6f9", padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Left Panel: Input Form & Action Buttons
        form_frame = tk.LabelFrame(
            main_frame,
            text="Student Details",
            font=("Segoe UI", 11, "bold"),
            bg="#ffffff",
            fg="#2c3e50",
            padx=15,
            pady=15,
            relief=tk.GROOVE,
        )
        form_frame.place(x=0, y=0, width=290, height=400)

        tk.Label(form_frame, text="Student ID:", font=("Segoe UI", 10), bg="#ffffff").grid(
            row=0, column=0, sticky="w", pady=6
        )
        self.entry_id = tk.Entry(form_frame, font=("Segoe UI", 10), width=22, relief=tk.SOLID, bd=1)
        self.entry_id.grid(row=0, column=1, pady=6, padx=(5, 0))

        tk.Label(form_frame, text="Name:", font=("Segoe UI", 10), bg="#ffffff").grid(
            row=1, column=0, sticky="w", pady=6
        )
        self.entry_name = tk.Entry(form_frame, font=("Segoe UI", 10), width=22, relief=tk.SOLID, bd=1)
        self.entry_name.grid(row=1, column=1, pady=6, padx=(5, 0))

        tk.Label(form_frame, text="Age:", font=("Segoe UI", 10), bg="#ffffff").grid(
            row=2, column=0, sticky="w", pady=6
        )
        self.entry_age = tk.Entry(form_frame, font=("Segoe UI", 10), width=22, relief=tk.SOLID, bd=1)
        self.entry_age.grid(row=2, column=1, pady=6, padx=(5, 0))

        tk.Label(form_frame, text="Marks (0-100):", font=("Segoe UI", 10), bg="#ffffff").grid(
            row=3, column=0, sticky="w", pady=6
        )
        self.entry_marks = tk.Entry(form_frame, font=("Segoe UI", 10), width=22, relief=tk.SOLID, bd=1)
        self.entry_marks.grid(row=3, column=1, pady=6, padx=(5, 0))

        for entry in (self.entry_id, self.entry_name, self.entry_age, self.entry_marks):
            entry.bind("<Return>", lambda event: self.add_student())

        # Action Buttons
        btn_frame = tk.Frame(form_frame, bg="#ffffff")
        btn_frame.grid(row=4, column=0, columnspan=2, pady=(20, 5))

        btn_specs = [
            ("Add Student", "#27ae60", self.add_student),
            ("Update Student", "#2980b9", self.update_student),
            ("Delete Student", "#c0392b", self.delete_student),
            ("Clear Fields", "#7f8c8d", self.clear_fields),
        ]

        for idx, (label, color, cmd) in enumerate(btn_specs):
            btn = tk.Button(
                btn_frame,
                text=label,
                bg=color,
                fg="#ffffff",
                font=("Segoe UI", 9, "bold"),
                width=14,
                pady=6,
                relief=tk.FLAT,
                cursor="hand2",
                command=cmd,
            )
            btn.grid(row=idx // 2, column=idx % 2, padx=4, pady=5)

        # Right Panel: Search & Student Records Table
        right_frame = tk.LabelFrame(
            main_frame,
            text="Student Records",
            font=("Segoe UI", 11, "bold"),
            bg="#ffffff",
            fg="#2c3e50",
            padx=12,
            pady=12,
            relief=tk.GROOVE,
        )
        right_frame.place(x=305, y=0, width=425, height=400)

        # Search Bar
        search_frame = tk.Frame(right_frame, bg="#ffffff")
        search_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(search_frame, text="Search ID:", font=("Segoe UI", 10), bg="#ffffff").pack(side=tk.LEFT)
        self.entry_search = tk.Entry(search_frame, font=("Segoe UI", 10), width=16, relief=tk.SOLID, bd=1)
        self.entry_search.pack(side=tk.LEFT, padx=6)

        tk.Button(
            search_frame,
            text="Search",
            bg="#34495e",
            fg="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.search_student,
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            search_frame,
            text="Show All",
            bg="#95a5a6",
            fg="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.refresh_table,
        ).pack(side=tk.LEFT, padx=2)

        # Treeview Table
        table_container = tk.Frame(right_frame, bg="#ffffff")
        table_container.pack(fill=tk.BOTH, expand=True)

        columns = ("id", "name", "age", "marks")
        self.tree = ttk.Treeview(table_container, columns=columns, show="headings", selectmode="browse")

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("age", text="Age")
        self.tree.heading("marks", text="Marks")

        self.tree.column("id", width=70, anchor="center")
        self.tree.column("name", width=160, anchor="w")
        self.tree.column("age", width=65, anchor="center")
        self.tree.column("marks", width=75, anchor="center")

        scrollbar = ttk.Scrollbar(table_container, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)
        self.entry_search.bind("<Return>", lambda event: self.search_student())

    def validate_inputs(self):
        student_id = self.entry_id.get().strip()
        name = self.entry_name.get().strip()
        age_str = self.entry_age.get().strip()
        marks_str = self.entry_marks.get().strip()

        if not student_id or not name or not age_str or not marks_str:
            messagebox.showwarning("Input Error", "All fields are required!")
            return None

        try:
            age = int(age_str)
            marks = float(marks_str)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values for Age and Marks!")
            return None

        if age <= 0 or marks < 0 or marks > 100:
            messagebox.showerror("Validation Error", "Invalid age or marks! (Age > 0, Marks: 0–100)")
            return None

        return student_id, name, age, marks

    def add_student(self):
        validated = self.validate_inputs()
        if not validated:
            return

        student_id, name, age, marks = validated

        for student in Student.students:
            if student.student_id == student_id:
                messagebox.showerror("Duplicate ID", "Student ID already exists!")
                return

        new_student = Student(student_id, name, age, marks)
        Student.students.append(new_student)
        if not Student.save():
            messagebox.showerror("Save Error", "The student was changed, but could not be saved to disk.")
            return

        self.refresh_table()
        self.clear_fields()
        messagebox.showinfo("Success", "Student added successfully!")

    def update_student(self):
        validated = self.validate_inputs()
        if not validated:
            return

        student_id, name, age, marks = validated

        for student in Student.students:
            if student.student_id == student_id:
                student.name = name
                student.age = age
                student.marks = marks
                if not Student.save():
                    messagebox.showerror("Save Error", "The update could not be saved to disk.")
                    return
                self.refresh_table()
                self.clear_fields()
                messagebox.showinfo("Success", "Student updated successfully!")
                return

        messagebox.showerror("Not Found", "Student ID not found!")

    def delete_student(self):
        student_id = self.entry_id.get().strip()
        if not student_id:
            messagebox.showwarning("Selection Error", "Enter or select a Student ID to delete.")
            return

        for student in Student.students:
            if student.student_id == student_id:
                confirm = messagebox.askyesno("Confirm Delete", f"Delete student '{student.name}' (ID: {student_id})?")
                if confirm:
                    Student.students.remove(student)
                    if not Student.save():
                        messagebox.showerror("Save Error", "The deletion could not be saved to disk.")
                        return
                    self.refresh_table()
                    self.clear_fields()
                    messagebox.showinfo("Success", "Student deleted successfully!")
                return

        messagebox.showerror("Not Found", "Student ID not found!")

    def search_student(self):
        search_id = self.entry_search.get().strip()
        if not search_id:
            messagebox.showwarning("Search Error", "Enter a Student ID to search.")
            return

        for row in self.tree.get_children():
            self.tree.delete(row)

        for student in Student.students:
            if student.student_id == search_id:
                self.tree.insert("", tk.END, values=(student.student_id, student.name, student.age, student.marks))
                return

        messagebox.showinfo("Not Found", "Student not found!")
        self.refresh_table()

    def refresh_table(self):
        self.entry_search.delete(0, tk.END)
        for row in self.tree.get_children():
            self.tree.delete(row)

        for student in Student.students:
            self.tree.insert("", tk.END, values=(student.student_id, student.name, student.age, student.marks))

    def on_row_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        self.clear_fields()
        self.entry_id.insert(0, values[0])
        self.entry_name.insert(0, values[1])
        self.entry_age.insert(0, values[2])
        self.entry_marks.insert(0, values[3])

    def clear_fields(self):
        self.entry_id.delete(0, tk.END)
        self.entry_name.delete(0, tk.END)
        self.entry_age.delete(0, tk.END)
        self.entry_marks.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementGUI(root)
    root.mainloop()
