import os
import sqlite3

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(ROOT_DIR, "dental.db")
CLINIC_DB_PATH = os.path.join(ROOT_DIR, "Clinic", "dental.db")

def get_db_connection(app=None):
    """Returns a connection to the unified SQLite database."""
    return sqlite3.connect(DB_PATH)

def init_db(app=None):
    """Creates all required tables, migrates legacy data, and seeds defaults."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # 1. Appointments
    c.execute('''
        CREATE TABLE IF NOT EXISTS Appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Patient_Name TEXT NOT NULL,
            Age TEXT,
            Gender TEXT,
            Contact TEXT,
            Address1 TEXT,
            Address2 TEXT,
            Mobile_Number1 TEXT,
            Mobile_Number2 TEXT,
            Date TEXT,
            Time TEXT,
            Email_id TEXT,
            Notes TEXT
        )
    ''')

    # 2. Patients Master
    c.execute('''
        CREATE TABLE IF NOT EXISTS Patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Patient_ID TEXT UNIQUE,
            Reg_No TEXT,
            Patient_Name TEXT NOT NULL,
            Age TEXT,
            Gender TEXT,
            Contact TEXT,
            Address1 TEXT,
            Address2 TEXT,
            Mobile_Number1 TEXT,
            Mobile_Number2 TEXT,
            Email_id TEXT,
            Notes TEXT,
            Created_Date TEXT
        )
    ''')

    # 3. Doctors
    c.execute('''
        CREATE TABLE IF NOT EXISTS Doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Reg_No TEXT,
            First_Name TEXT NOT NULL,
            Last_Name TEXT,
            Sex TEXT,
            Qualification TEXT,
            Designation TEXT,
            Address TEXT,
            City TEXT,
            Phone TEXT,
            Mobile TEXT,
            Email TEXT
        )
    ''')

    # 4. Bills
    c.execute('''
        CREATE TABLE IF NOT EXISTS Bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Bill_No TEXT UNIQUE,
            Patient_ID TEXT,
            Reg_No TEXT,
            Patient_Name TEXT,
            Date TEXT,
            Total_Amount REAL DEFAULT 0,
            Discount REAL DEFAULT 0,
            Net_Amount REAL DEFAULT 0,
            Paid_Amount REAL DEFAULT 0,
            Balance_Due REAL DEFAULT 0,
            Comments TEXT,
            Doctor_Notes TEXT
        )
    ''')

    # 5. Bill Treatments
    c.execute('''
        CREATE TABLE IF NOT EXISTS Bill_Treatments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Bill_ID INTEGER,
            Tooth_No TEXT,
            Treatment TEXT,
            Amount REAL DEFAULT 0,
            Doctor TEXT,
            Type TEXT,
            FOREIGN KEY (Bill_ID) REFERENCES Bills(id) ON DELETE CASCADE
        )
    ''')

    # 6. Bill Accounts
    c.execute('''
        CREATE TABLE IF NOT EXISTS Bill_Accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Bill_ID INTEGER,
            Date TEXT,
            Debit REAL DEFAULT 0,
            Credit REAL DEFAULT 0,
            Particulars TEXT,
            Balance REAL DEFAULT 0,
            FOREIGN KEY (Bill_ID) REFERENCES Bills(id) ON DELETE CASCADE
        )
    ''')

    # 7. Receipts & Payments
    c.execute('''
        CREATE TABLE IF NOT EXISTS Receipts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_type TEXT NOT NULL,
            CHS_NO TEXT NOT NULL,
            DATE TEXT NOT NULL,
            PAID_TO TEXT,
            ADDRESS TEXT,
            Narration TEXT,
            A_C_HEAD TEXT,
            AMOUNT REAL NOT NULL
        )
    ''')

    # 8. Account Heads
    c.execute('''
        CREATE TABLE IF NOT EXISTS Heads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            head_name TEXT UNIQUE NOT NULL,
            head_type TEXT NOT NULL
        )
    ''')

    # 9. Banks Master
    c.execute('''
        CREATE TABLE IF NOT EXISTS Banks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bank_code TEXT,
            bank_name TEXT UNIQUE NOT NULL,
            branch_name TEXT,
            ifsc_code TEXT,
            balance REAL DEFAULT 0.0
        )
    ''')

    # 10. Journal
    c.execute('''
        CREATE TABLE IF NOT EXISTS Journal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voucher_no TEXT NOT NULL,
            date TEXT NOT NULL,
            debit_head TEXT NOT NULL,
            credit_head TEXT NOT NULL,
            narration TEXT,
            amount REAL NOT NULL
        )
    ''')

    # 11. Suppliers Master
    c.execute('''
        CREATE TABLE IF NOT EXISTS Suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Supplier_Name TEXT UNIQUE NOT NULL,
            Address TEXT,
            Phone TEXT,
            Opening_Balance REAL DEFAULT 0
        )
    ''')

    # 12. Supplier Ledger
    c.execute('''
        CREATE TABLE IF NOT EXISTS Supplier_Ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Supplier_ID INTEGER NOT NULL,
            Date TEXT,
            Inv_No TEXT,
            Particulars TEXT,
            Receipt REAL DEFAULT 0,
            Payment REAL DEFAULT 0,
            FOREIGN KEY (Supplier_ID) REFERENCES Suppliers(id) ON DELETE CASCADE
        )
    ''')

    # 13. Supplier Products
    c.execute('''
        CREATE TABLE IF NOT EXISTS Supplier_Products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Supplier_ID INTEGER NOT NULL,
            Product TEXT,
            Rate REAL DEFAULT 0,
            Qty INTEGER DEFAULT 0,
            Amount REAL DEFAULT 0,
            FOREIGN KEY (Supplier_ID) REFERENCES Suppliers(id) ON DELETE CASCADE
        )
    ''')

    # 14. Stock Register / Materials Inventory
    c.execute('''
        CREATE TABLE IF NOT EXISTS Stock_Register (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Item_Name TEXT UNIQUE NOT NULL,
            Category TEXT,
            Quantity INTEGER DEFAULT 0,
            Unit_Price REAL DEFAULT 0,
            Reorder_Level INTEGER DEFAULT 5,
            Supplier_Name TEXT,
            Last_Updated TEXT
        )
    ''')

    # 15. Medicines
    c.execute('''
        CREATE TABLE IF NOT EXISTS Medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Medicine_Name TEXT UNIQUE NOT NULL,
            Category TEXT,
            Dosage TEXT,
            Quantity INTEGER DEFAULT 0,
            Unit_Price REAL DEFAULT 0,
            Expiry_Date TEXT,
            Manufacturer TEXT
        )
    ''')

    # 16. Diseases, Complaints, ContraIndications
    c.execute('''
        CREATE TABLE IF NOT EXISTS Diseases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Disease TEXT UNIQUE NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Complaint TEXT UNIQUE NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS ContraIndications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Indication TEXT UNIQUE NOT NULL
        )
    ''')

    # 17. Labs, Shades, Works, Lab Payments
    c.execute('''
        CREATE TABLE IF NOT EXISTS Labs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Lab_Name TEXT UNIQUE NOT NULL,
            Contact_Person TEXT,
            Phone TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Shades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Shade TEXT UNIQUE NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Works (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Work TEXT UNIQUE NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Lab_Payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Lab_Name TEXT NOT NULL,
            Issue_Date TEXT,
            Patient_ID TEXT,
            Patient_Name TEXT,
            Particular TEXT,
            Dr REAL DEFAULT 0,
            Cr REAL DEFAULT 0,
            Receipt TEXT
        )
    ''')

    # 18. ID Formats & Settings
    c.execute('''
        CREATE TABLE IF NOT EXISTS ID_Formats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            format_name TEXT UNIQUE NOT NULL,
            prefix TEXT,
            digits INTEGER DEFAULT 4,
            current_value INTEGER DEFAULT 1
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Clinic_Settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Treatment_Fees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Treatment TEXT UNIQUE NOT NULL,
            Rate REAL NOT NULL DEFAULT 0,
            Amount REAL NOT NULL DEFAULT 0
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Consultant_Rates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Doctor_Name TEXT NOT NULL,
            Treatment TEXT NOT NULL,
            Rate REAL NOT NULL DEFAULT 0,
            UNIQUE(Doctor_Name, Treatment)
        )
    ''')

    # 19. Leaves & Clinic Timing
    c.execute('''
        CREATE TABLE IF NOT EXISTS Leaves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Doctor_Name TEXT NOT NULL,
            From_Date TEXT NOT NULL,
            To_Date TEXT NOT NULL,
            Reason TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS Clinic_Timing (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Day_Name TEXT UNIQUE NOT NULL,
            Open_Time TEXT,
            Close_Time TEXT,
            Is_Open INTEGER DEFAULT 1
        )
    ''')

    # 20. Prescriptions & Letterpad
    c.execute('''
        CREATE TABLE IF NOT EXISTS Prescriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Patient_ID TEXT,
            Patient_Name TEXT,
            Date TEXT,
            Doctor TEXT,
            Complaints TEXT,
            Diagnosis TEXT,
            Medicines TEXT,
            Advice TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS letterpad (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            address TEXT,
            phone TEXT,
            email TEXT,
            website TEXT,
            logo TEXT
        )
    ''')

    # Column Migrations for existing tables
    def ensure_column(table_name, column_name, column_type):
        try:
            c.execute(f"PRAGMA table_info({table_name})")
            existing_cols = [r[1] for r in c.fetchall()]
            if column_name not in existing_cols:
                c.execute(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {column_type}")
                print(f"Added column '{column_name}' to '{table_name}'")
        except Exception as e:
            print(f"Migration note for {table_name}.{column_name}: {e}")

    ensure_column("Bills", "Bill_No", "TEXT")
    ensure_column("Bills", "Discount", "REAL DEFAULT 0")
    ensure_column("Bills", "Net_Amount", "REAL DEFAULT 0")
    ensure_column("Bills", "Paid_Amount", "REAL DEFAULT 0")
    ensure_column("Receipts", "description", "TEXT")
    ensure_column("Medicines", "Product_Name", "TEXT")

    # Migrate from Clinic/dental.db if present
    if os.path.exists(CLINIC_DB_PATH) and os.path.abspath(CLINIC_DB_PATH) != os.path.abspath(DB_PATH):
        try:
            clinic_conn = sqlite3.connect(CLINIC_DB_PATH)
            clinic_c = clinic_conn.cursor()
            clinic_c.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = clinic_c.fetchall()
            for t in tables:
                tname = t[0]
                if tname.startswith("sqlite_"):
                    continue
                try:
                    clinic_c.execute(f"SELECT * FROM {tname}")
                    rows = clinic_c.fetchall()
                    if rows:
                        clinic_c.execute(f"PRAGMA table_info({tname})")
                        cols = [col[1] for col in clinic_c.fetchall()]
                        placeholders = ",".join(["?"] * len(cols))
                        col_str = ",".join(cols)
                        c.executemany(f"INSERT OR IGNORE INTO {tname} ({col_str}) VALUES ({placeholders})", rows)
                except Exception as ex:
                    print(f"Migration notice for {tname}: {ex}")
            clinic_conn.close()
        except Exception as e:
            print("Migration warning:", e)

    # Seed Defaults
    # Account Heads
    c.execute("SELECT COUNT(*) FROM Heads")
    if c.fetchone()[0] == 0:
        default_heads = [
            ("Doctor Fees", "Income"),
            ("Laboratory Expense", "Expense"),
            ("Material / Dental Supplies", "Expense"),
            ("Rent & Facilities", "Expense"),
            ("Salary & Wages", "Expense"),
            ("Electricity / Utilities", "Expense"),
            ("Equipment Purchase/Maintenance", "Expense"),
            ("Office & Administrative", "Expense"),
            ("Miscellaneous Expense", "Expense")
        ]
        c.executemany("INSERT INTO Heads (head_name, head_type) VALUES (?, ?)", default_heads)

    # Banks
    c.execute("SELECT COUNT(*) FROM Banks")
    if c.fetchone()[0] == 0:
        default_banks = [
            ("BNK001", "State Bank of India", "Main Branch", "SBIN0001001", 50000.0),
            ("BNK002", "HDFC Bank", "Main Branch", "HDFC0000123", 25000.0),
            ("BNK003", "ICICI Bank", "City Branch", "ICIC0000456", 15000.0),
            ("BNK004", "Axis Bank", "Civil Lines", "UTIB0000789", 10000.0)
        ]
        c.executemany("INSERT INTO Banks (bank_code, bank_name, branch_name, ifsc_code, balance) VALUES (?, ?, ?, ?, ?)", default_banks)

    # Treatment Fees
    c.execute("SELECT COUNT(*) FROM Treatment_Fees")
    if c.fetchone()[0] == 0:
        defaults_fees = [
            ("Consultation", 200, 200),
            ("Cleaning & Scaling", 600, 600),
            ("Dental Filling (Composite)", 800, 800),
            ("Tooth Extraction", 1200, 1200),
            ("Root Canal Treatment (RCT)", 4000, 4000),
            ("Crown (PFM)", 5000, 5000),
            ("Crown (Zirconia)", 9000, 9000),
            ("Dental Implant", 25000, 25000),
            ("Denture Complete Set", 15000, 15000),
            ("X-Ray Digital (RVG)", 300, 300)
        ]
        c.executemany("INSERT INTO Treatment_Fees (Treatment, Rate, Amount) VALUES (?, ?, ?)", defaults_fees)

    # ID Formats
    c.execute("SELECT COUNT(*) FROM ID_Formats")
    if c.fetchone()[0] == 0:
        default_formats = [
            ("Patient ID", "PAT-", 4, 1),
            ("Registration No", "REG-", 4, 1),
            ("Bill No", "INV-", 4, 1),
            ("Voucher No", "VCH-", 4, 1),
            ("Lab Job No", "LAB-", 4, 1)
        ]
        c.executemany("INSERT INTO ID_Formats (format_name, prefix, digits, current_value) VALUES (?, ?, ?, ?)", default_formats)

    # Clinic Settings
    c.execute("INSERT OR IGNORE INTO Clinic_Settings (key, value) VALUES ('clinic_name', 'Dr. Anoop''s Dental Clinic')")
    c.execute("INSERT OR IGNORE INTO Clinic_Settings (key, value) VALUES ('address', 'West Gate, Vaikom, Kottayam Dist, Kerala - 686141')")
    c.execute("INSERT OR IGNORE INTO Clinic_Settings (key, value) VALUES ('phone', '+91 94471 00000')")
    c.execute("INSERT OR IGNORE INTO Clinic_Settings (key, value) VALUES ('currency_symbol', '₹')")

    # Sample Doctors
    c.execute("SELECT COUNT(*) FROM Doctors")
    if c.fetchone()[0] == 0:
        sample_doctors = [
            ("REG101", "Anoop", "Kumar", "Male", "BDS, MDS", "Chief Dental Surgeon", "West Gate", "Vaikom", "04829-222333", "9447111222", "dr.anoop@dental.com"),
            ("REG102", "Priya", "Nair", "Female", "BDS", "Orthodontist", "Main Road", "Kottayam", "0481-2567890", "9847222333", "dr.priya@dental.com")
        ]
        c.executemany("INSERT INTO Doctors (Reg_No, First_Name, Last_Name, Sex, Qualification, Designation, Address, City, Phone, Mobile, Email) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", sample_doctors)

    # Sample Medicines
    c.execute("SELECT COUNT(*) FROM Medicines")
    if c.fetchone()[0] == 0:
        sample_meds = [
            ("Amoxicillin 500mg", "Antibiotic", "1 capsule thrice daily", 100, 15.0, "2027-12-31", "Cipla"),
            ("Paracetamol 650mg", "Analgesic", "1 tablet as needed", 200, 5.0, "2027-10-31", "Sun Pharma"),
            ("Metronidazole 400mg", "Antibiotic", "1 tablet twice daily", 150, 10.0, "2027-08-31", "Mankind"),
            ("Ibuprofen 400mg", "Anti-inflammatory", "1 tablet after food", 120, 8.0, "2027-09-30", "Abbott"),
            ("Chlorhexidine Mouthwash", "Antiseptic", "15ml rinse twice daily", 50, 120.0, "2026-11-30", "ICPA")
        ]
        c.executemany("INSERT INTO Medicines (Medicine_Name, Category, Dosage, Quantity, Unit_Price, Expiry_Date, Manufacturer) VALUES (?, ?, ?, ?, ?, ?, ?)", sample_meds)

    # Sample Diseases & Complaints
    c.execute("SELECT COUNT(*) FROM Diseases")
    if c.fetchone()[0] == 0:
        sample_diseases = [("Dental Caries",), ("Gingivitis",), ("Periodontitis",), ("Pulpitis",), ("Impacted Wisdom Tooth",)]
        c.executemany("INSERT INTO Diseases (Disease) VALUES (?)", sample_diseases)

    c.execute("SELECT COUNT(*) FROM Complaints")
    if c.fetchone()[0] == 0:
        sample_complaints = [("Severe Toothache",), ("Sensitivity to cold/hot",), ("Bleeding Gums",), ("Swelling in jaw",), ("Broken Tooth",)]
        c.executemany("INSERT INTO Complaints (Complaint) VALUES (?)", sample_complaints)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DB_PATH)
