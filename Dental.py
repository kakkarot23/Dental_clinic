import os
import sqlite3
import sys
import csv
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CLINIC_DIR = os.path.join(SCRIPT_DIR, "Clinic")
if CLINIC_DIR not in sys.path:
    sys.path.insert(0, CLINIC_DIR)

import db_init

from registration import Registration
from personal import Personal
from files import Files
from accounts import Accounts
from reports import Reports
from materials import Materials
    
class dental:
    def __init__(self):
        db_init.init_db()
        self.root = tk.Tk()
        self.root.title("Dr.Anoop's Dental Clinic")
        self.root.state("zoomed")

        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.tkinter_dir = self.script_dir
        self.db_path = db_init.DB_PATH
        self.current_file = None
        self.login_username = "admin"
        self.login_password = "admin"

        self.menu()
        self.create_nav()
        self.dental()
        self.root.mainloop() 

    def get_db_connection(self):
        return db_init.get_db_connection(self)

    def menu(self):
        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Close Workspace", command=self.clear_workspace)
        file_menu.add_separator()
        file_menu.add_command(label="Export DB Summary", command=self.export_db_summary)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        menu_bar.add_cascade(label="File", menu=file_menu)

        # Edit Menu
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="Cut", command=lambda: self.root.focus_get().event_generate("<<Cut>>") if self.root.focus_get() else None)
        edit_menu.add_command(label="Copy", command=lambda: self.root.focus_get().event_generate("<<Copy>>") if self.root.focus_get() else None)
        edit_menu.add_command(label="Paste", command=lambda: self.root.focus_get().event_generate("<<Paste>>") if self.root.focus_get() else None)
        edit_menu.add_separator()
        edit_menu.add_command(label="Clear Focus", command=lambda: self.root.focus_set())
        menu_bar.add_cascade(label="Edit", menu=edit_menu)

        # Tools Menu
        tools_menu = tk.Menu(menu_bar, tearoff=0)
        tools_menu.add_command(label="Sqlite Database Explorer", command=self.open_db_explorer)
        tools_menu.add_command(label="Export Database to CSV", command=self.export_db_csv)
        menu_bar.add_cascade(label="Tools", menu=tools_menu)

        self.root.config(menu=menu_bar)

    def open_db_explorer(self):
        win = tk.Toplevel(self.root)
        win.title("SQLite Database Explorer")
        win.geometry("900x600")
        
        tk.Label(win, text="Database Tables Explorer", font=("Arial", 14, "bold"), fg="navy").pack(pady=10)
        
        frame_top = tk.Frame(win)
        frame_top.pack(fill="x", padx=15, pady=5)
        
        tk.Label(frame_top, text="Select Table:", font=("Arial", 11, "bold")).pack(side="left", padx=5)
        
        conn = self.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
        tables = [r[0] for r in cursor.fetchall()]
        conn.close()
        
        combo_tables = ttk.Combobox(frame_top, values=tables, font=("Arial", 10), state="readonly", width=25)
        if tables:
            combo_tables.current(0)
        combo_tables.pack(side="left", padx=5)
        
        tree_frame = tk.Frame(win)
        tree_frame.pack(fill="both", expand=True, padx=15, pady=10)
        
        tree = ttk.Treeview(tree_frame, show="headings")
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        lbl_status = tk.Label(win, text="0 records found", font=("Arial", 10, "italic"))
        lbl_status.pack(pady=5)
        
        def load_table_data(event=None):
            tname = combo_tables.get()
            if not tname:
                return
            for item in tree.get_children():
                tree.delete(item)
            try:
                conn = self.get_db_connection()
                cursor = conn.cursor()
                cursor.execute(f"PRAGMA table_info({tname})")
                cols = [col[1] for col in cursor.fetchall()]
                
                tree["columns"] = cols
                for col in cols:
                    tree.heading(col, text=col)
                    tree.column(col, width=120, anchor="w")
                    
                cursor.execute(f"SELECT * FROM {tname}")
                rows = cursor.fetchall()
                conn.close()
                
                for row in rows:
                    tree.insert("", "end", values=row)
                lbl_status.config(text=f"Total {len(rows)} records in table '{tname}'")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load table '{tname}': {e}")
                
        combo_tables.bind("<<ComboboxSelected>>", load_table_data)
        btn_load = tk.Button(frame_top, text="Load Data", font=("Arial", 10, "bold"), bg="#1565C0", fg="white", command=load_table_data)
        btn_load.pack(side="left", padx=10)
        
        if tables:
            load_table_data()

    def export_db_summary(self):
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
            tables = cursor.fetchall()
            summary = []
            for t in tables:
                tname = t[0]
                cursor.execute(f"SELECT COUNT(*) FROM {tname}")
                cnt = cursor.fetchone()[0]
                summary.append(f"Table '{tname}': {cnt} records")
            conn.close()
            messagebox.showinfo("Database Summary", "\n".join(summary))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export summary: {e}")

    def export_db_csv(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")], title="Save Database Dump as CSV")
        if not filepath:
            return
        try:
            conn = self.get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
            tables = [t[0] for t in cursor.fetchall()]
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                for tname in tables:
                    writer.writerow([f"=== TABLE: {tname} ==="])
                    cursor.execute(f"PRAGMA table_info({tname})")
                    headers = [col[1] for col in cursor.fetchall()]
                    writer.writerow(headers)
                    cursor.execute(f"SELECT * FROM {tname}")
                    writer.writerows(cursor.fetchall())
                    writer.writerow([])
            conn.close()
            messagebox.showinfo("Success", f"Database successfully exported to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export CSV: {e}")

    def create_nav(self):
        buttonframe = tk.Frame(self.root)
        for col in range(12):
            buttonframe.columnconfigure(col, weight=1)

        nav_buttons = [
            ("Dental",self.dental),    
            ("Registration",self.registration),
            ("Files",self.files),
            ("Personal",self.personal),
            ("Materials",self.materials), 
            ("Accounts",self.accounts),
            ("Reports",self.reports),                                                                                                                              
            ("About us",self.aboutus),
        ]

        for idx, (text, command) in enumerate(nav_buttons):
            btn = tk.Button(buttonframe, text=text, font=("Arial", 14), command=command)
            btn.grid(row=0, column=idx + 1, sticky=tk.W + tk.E)

        tk.Button(buttonframe, text="Exit To Windows",font=("Arial", 14),fg="red",command=self.root.destroy,).grid(row=0, column=len(nav_buttons) + 1, sticky=tk.W + tk.E)

        tk.Button(buttonframe, text="Log off user", command=self.log, font=("Arial", 14)).grid(row=0, column=len(nav_buttons) + 2, sticky=tk.W + tk.E)

        buttonframe.pack(fill="x")

        status_bar = tk.Label(self.root, text="Ready  |  File > Open to load a document", bd=1, relief="sunken",anchor="w",).pack(side="bottom", fill="x")

    def clear_workspace(self):
        if hasattr(self, 'workspace') and self.workspace.winfo_exists():
            self.workspace.destroy()

    def dental(self):
        self.clear_workspace()
        self.workspace = tk.Frame(self.root, bd=3, relief="solid")
        self.workspace.pack(padx=10, pady=10, fill="both", expand=True)

        logo_path = os.path.join(self.tkinter_dir, "Clinic", "Dental_logo.png")
        if os.path.exists(logo_path):
            image = Image.open(logo_path).resize((200, 200))
            self.logo_photo = ImageTk.PhotoImage(image)
            tk.Label(self.workspace, image=self.logo_photo).place(relx=0.5, y=100, anchor='n')           
            
        tk.Label(self.workspace,text="Dr.Anoop's Anupam Dental Clinic",font=("Arial", 20,"bold")).place(x=500, y=400)
        tk.Label(self.workspace,text="West Gate, Vaikom",font=("Arial", 20,"bold")).place(x=560, y=435)
        tk.Label(self.workspace,text="Kottayam Dist",font=("Arial", 20,"bold")).place(x=575, y=470)
        tk.Label(self.workspace,text="Kerala - 686141",font=("Arial", 20,"bold")).place(x=570, y=505)

    def registration(self):
        Registration(self)

    def personal(self):
        Personal(self)

    def files(self):
        Files(self)

    def accounts(self):
        Accounts(self)

    def reports(self):
        Reports(self)

    def materials(self):
        Materials(self)

    def aboutus(self):
        self.clear_workspace()
        self.workspace = tk.Frame(self.root, bd=3, relief="solid")
        self.workspace.pack(padx=10, pady=10, fill="both", expand=True)

        logo_path = os.path.join(self.tkinter_dir, "Clinic", "Dental_logo.png")
        if os.path.exists(logo_path):
            image = Image.open(logo_path).resize((200, 200))
            self.logo_photo = ImageTk.PhotoImage(image)
            tk.Label(self.workspace, image=self.logo_photo).place(relx=0.5, y=100, anchor='n')           
            
        tk.Label(self.workspace,text="Dr.Anoop's Anupam Dental Clinic",font=("Arial", 20,"bold")).place(x=500, y=400)
        tk.Label(self.workspace,text="West Gate, Vaikom",font=("Arial", 20,"bold")).place(x=560, y=435)
        tk.Label(self.workspace,text="Kottayam Dist",font=("Arial", 20,"bold")).place(x=575, y=470)
        tk.Label(self.workspace,text="Kerala - 686141",font=("Arial", 20,"bold")).place(x=570, y=505)

    def get_db_connection(self):
        return sqlite3.connect(self.db_path)

    def log(self):
        self.clear_workspace()
        self.workspace = tk.Frame(self.root, bd=3, relief="solid")
        self.workspace.pack(padx=10, pady=10, fill="both", expand=True)

        login_frame = tk.Frame(self.workspace, bd=2, relief="groove", padx=30, pady=30)
        login_frame.place(relx=0.5, rely=0.45, anchor="center")

        logo_path = os.path.join(self.tkinter_dir, "Clinic", "Dental_logo.png")
        if os.path.exists(logo_path):
            image = Image.open(logo_path).resize((100, 100))
            self.logo_photo = ImageTk.PhotoImage(image)
            tk.Label(login_frame, image=self.logo_photo).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        tk.Label(login_frame, text="Login", font=("Arial", 16, "bold")).grid(row=1, column=0, columnspan=2, pady=(0, 20))

        tk.Label(login_frame, text="Username:", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        username_entry = tk.Entry(login_frame, font=("Arial", 12), width=25)
        username_entry.grid(row=2, column=1, padx=10, pady=10)

        tk.Label(login_frame, text="Password:", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        password_entry = tk.Entry(login_frame, font=("Arial", 12), width=25, show="*")
        password_entry.grid(row=3, column=1, padx=10, pady=10)

        def login():
            username = username_entry.get().strip()
            password = password_entry.get()

            if username == self.login_username and password == self.login_password:
                self.root.unbind("<Return>")
                messagebox.showinfo("Success", "Login complete")
                self.dental()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")
                password_entry.delete(0, tk.END)
                password_entry.focus_set()

        tk.Button(login_frame, text="Login", font=("Arial", 12), width=12, command=login).grid(row=4, column=0, columnspan=2, pady=(20, 0))

        username_entry.focus_set()
        self.root.bind("<Return>", lambda event: login())



if __name__ == "__main__": 
    app = dental()
