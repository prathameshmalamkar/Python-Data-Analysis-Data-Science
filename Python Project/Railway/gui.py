import tkinter as tk
from tkinter import ttk, messagebox
from railway_reservation_system import ReservationSystem


class RailwayGUI:
    def __init__(self, root):
        self.system = ReservationSystem()
        self.root = root
        self.root.title("Railway Reservation System")
        self.root.geometry("850x550")
        self.root.resizable(False, False)

        # Title Header
        header = tk.Label(
            root,
            text="Railway Reservation System",
            font=("Segoe UI", 18, "bold"),
            bg="#1e3d59",
            fg="white",
            pady=12,
        )
        header.pack(fill="x")

        # Notebook (Tabs)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.create_add_train_tab()
        self.create_view_trains_tab()
        self.create_book_ticket_tab()
        self.create_cancel_ticket_tab()
        self.create_view_reservations_tab()
        self.create_revenue_tab()

        # Refresh tables when switching tabs
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_change)

    # ---------------- TAB 1: ADD TRAIN ----------------
    def create_add_train_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Add Train")

        frame = ttk.LabelFrame(tab, text="Enter Train Details", padding=20)
        frame.place(relx=0.5, rely=0.45, anchor="center")

        fields = [
            "Train Number:",
            "Train Name:",
            "Source:",
            "Destination:",
            "Total Seats:",
            "Fare (Rs.):",
        ]
        self.train_entries = {}

        for idx, label_text in enumerate(fields):
            ttk.Label(frame, text=label_text, font=("Segoe UI", 10)).grid(
                row=idx, column=0, sticky="w", pady=8, padx=10
            )
            entry = ttk.Entry(frame, width=30, font=("Segoe UI", 10))
            entry.grid(row=idx, column=1, pady=8, padx=10)
            self.train_entries[label_text] = entry

        ttk.Button(frame, text="Add Train", command=self.handle_add_train).grid(
            row=len(fields), column=0, columnspan=2, pady=15
        )

    def handle_add_train(self):
        try:
            t_num = self.train_entries["Train Number:"].get().strip()
            t_name = self.train_entries["Train Name:"].get().strip()
            src = self.train_entries["Source:"].get().strip()
            dest = self.train_entries["Destination:"].get().strip()
            seats = int(self.train_entries["Total Seats:"].get().strip())
            fare = float(self.train_entries["Fare (Rs.):"].get().strip())

            if not all([t_num, t_name, src, dest]):
                messagebox.showwarning("Input Error", "All fields are required.")
                return

            success, msg = self.system.add_train(t_num, t_name, src, dest, seats, fare)
            if success:
                messagebox.showinfo("Success", msg)
                for entry in self.train_entries.values():
                    entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Invalid Input", "Seats must be an integer and Fare must be a number.")

    # ---------------- TAB 2: VIEW & SEARCH TRAINS ----------------
    def create_view_trains_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="View / Search Trains")

        # Search Bar
        search_frame = ttk.Frame(tab, padding=10)
        search_frame.pack(fill="x")

        ttk.Label(search_frame, text="Search by Train Number:").pack(side="left", padx=5)
        self.search_entry = ttk.Entry(search_frame, width=20)
        self.search_entry.pack(side="left", padx=5)

        ttk.Button(search_frame, text="Search", command=self.search_train).pack(side="left", padx=5)
        ttk.Button(search_frame, text="Show All", command=self.refresh_trains_table).pack(side="left", padx=5)

        # Treeview Table
        columns = ("number", "name", "source", "destination", "total", "available", "fare")
        self.trains_tree = ttk.Treeview(tab, columns=columns, show="headings", height=15)

        headings = [
            ("number", "Train No."),
            ("name", "Train Name"),
            ("source", "Source"),
            ("destination", "Destination"),
            ("total", "Total Seats"),
            ("available", "Available"),
            ("fare", "Fare (Rs.)"),
        ]
        for col, text in headings:
            self.trains_tree.heading(col, text=text)
            self.trains_tree.column(col, width=110, anchor="center")

        self.trains_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_trains_table(self, train_list=None):
        for row in self.trains_tree.get_children():
            self.trains_tree.delete(row)

        trains = train_list if train_list is not None else self.system.trains
        for t in trains:
            self.trains_tree.insert(
                "",
                tk.END,
                values=(
                    t.train_number,
                    t.train_name,
                    t.source,
                    t.destination,
                    t.total_seats,
                    t.available_seats,
                    f"{t.fare:.2f}",
                ),
            )

    def search_train(self):
        t_num = self.search_entry.get().strip()
        if not t_num:
            self.refresh_trains_table()
            return
        train = self.system.find_train(t_num)
        if train:
            self.refresh_trains_table([train])
        else:
            messagebox.showinfo("Not Found", f"No train found with number '{t_num}'.")

    # ---------------- TAB 3: BOOK TICKET ----------------
    def create_book_ticket_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Book Ticket")

        frame = ttk.LabelFrame(tab, text="Passenger & Booking Details", padding=20)
        frame.place(relx=0.5, rely=0.45, anchor="center")

        fields = ["PNR Number:", "Passenger Name:", "Train Number:", "Number of Seats:"]
        self.book_entries = {}

        for idx, label_text in enumerate(fields):
            ttk.Label(frame, text=label_text, font=("Segoe UI", 10)).grid(
                row=idx, column=0, sticky="w", pady=10, padx=10
            )
            entry = ttk.Entry(frame, width=30, font=("Segoe UI", 10))
            entry.grid(row=idx, column=1, pady=10, padx=10)
            self.book_entries[label_text] = entry

        ttk.Button(frame, text="Confirm Booking", command=self.handle_book_ticket).grid(
            row=len(fields), column=0, columnspan=2, pady=15
        )

    def handle_book_ticket(self):
        try:
            pnr = self.book_entries["PNR Number:"].get().strip()
            name = self.book_entries["Passenger Name:"].get().strip()
            t_num = self.book_entries["Train Number:"].get().strip()
            seats = int(self.book_entries["Number of Seats:"].get().strip())

            if not all([pnr, name, t_num]):
                messagebox.showwarning("Input Error", "All fields are required.")
                return

            success, msg = self.system.book_ticket(pnr, name, t_num, seats)
            if success:
                messagebox.showinfo("Booking Confirmed", msg)
                for entry in self.book_entries.values():
                    entry.delete(0, tk.END)
            else:
                messagebox.showerror("Booking Failed", msg)
        except ValueError:
            messagebox.showerror("Invalid Input", "Number of seats must be an integer.")

    # ---------------- TAB 4: CANCEL TICKET ----------------
    def create_cancel_ticket_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Cancel Ticket")

        frame = ttk.LabelFrame(tab, text="Cancel Reservation", padding=25)
        frame.place(relx=0.5, rely=0.4, anchor="center")

        ttk.Label(frame, text="Enter PNR Number:", font=("Segoe UI", 10)).grid(
            row=0, column=0, padx=10, pady=10
        )
        self.cancel_pnr_entry = ttk.Entry(frame, width=25, font=("Segoe UI", 10))
        self.cancel_pnr_entry.grid(row=0, column=1, padx=10, pady=10)

        ttk.Button(frame, text="Cancel Ticket", command=self.handle_cancel_ticket).grid(
            row=1, column=0, columnspan=2, pady=15
        )

    def handle_cancel_ticket(self):
        pnr = self.cancel_pnr_entry.get().strip()
        if not pnr:
            messagebox.showwarning("Input Error", "Please enter a PNR number.")
            return

        success, msg = self.system.cancel_ticket(pnr)
        if success:
            messagebox.showinfo("Cancelled", msg)
            self.cancel_pnr_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", msg)

    # ---------------- TAB 5: VIEW RESERVATIONS ----------------
    def create_view_reservations_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="View Reservations")

        columns = ("pnr", "passenger", "train", "seats", "fare")
        self.res_tree = ttk.Treeview(tab, columns=columns, show="headings", height=16)

        headings = [
            ("pnr", "PNR"),
            ("passenger", "Passenger Name"),
            ("train", "Train Name"),
            ("seats", "Seats Booked"),
            ("fare", "Total Fare (Rs.)"),
        ]
        for col, text in headings:
            self.res_tree.heading(col, text=text)
            self.res_tree.column(col, width=150, anchor="center")

        self.res_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_reservations_table(self):
        for row in self.res_tree.get_children():
            self.res_tree.delete(row)

        for r in self.system.reservations:
            self.res_tree.insert(
                "",
                tk.END,
                values=(
                    r.pnr,
                    r.passenger_name,
                    r.train.train_name,
                    r.seats,
                    f"{r.totalFare:.2f}",
                ),
            )

    # ---------------- TAB 6: REVENUE ----------------
    def create_revenue_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Total Revenue")

        frame = ttk.LabelFrame(tab, text="Financial Summary", padding=30)
        frame.place(relx=0.5, rely=0.4, anchor="center")

        self.revenue_label = tk.Label(
            frame,
            text="Total Revenue: Rs. 0.00",
            font=("Segoe UI", 16, "bold"),
            fg="#2e7d32",
        )
        self.revenue_label.pack(pady=10)

        self.bookings_count_label = tk.Label(
            frame,
            text="Total Active Reservations: 0",
            font=("Segoe UI", 11),
        )
        self.bookings_count_label.pack(pady=5)

    def refresh_revenue(self):
        total = self.system.calculate_revenue()
        count = len(self.system.reservations)
        self.revenue_label.config(text=f"Total Revenue: Rs. {total:.2f}")
        self.bookings_count_label.config(text=f"Total Active Reservations: {count}")

    # ---------------- TAB CHANGE LISTENER ----------------
    def on_tab_change(self, event):
        selected_tab = self.notebook.tab(self.notebook.select(), "text")
        if selected_tab == "View / Search Trains":
            self.refresh_trains_table()
        elif selected_tab == "View Reservations":
            self.refresh_reservations_table()
        elif selected_tab == "Total Revenue":
            self.refresh_revenue()


if __name__ == "__main__":
    root = tk.Tk()
    app = RailwayGUI(root)
    root.mainloop()