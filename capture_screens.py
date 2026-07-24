import os
import sys
import time
import tkinter as tk
from PIL import ImageGrab

# Ensure correct path settings
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
CLINIC_DIR = os.path.join(SCRIPT_DIR, "Clinic")
if CLINIC_DIR not in sys.path:
    sys.path.insert(0, CLINIC_DIR)

# Mock messagebox & dialogs to prevent blocking
from tkinter import messagebox, filedialog
messagebox.showinfo = lambda *a, **k: print("MOCK showinfo:", a)
messagebox.showwarning = lambda *a, **k: print("MOCK showwarning:", a)
messagebox.showerror = lambda *a, **k: print("MOCK showerror:", a)
messagebox.askyesno = lambda *a, **k: True
messagebox.askokcancel = lambda *a, **k: True
filedialog.asksaveasfilename = lambda *a, **k: os.path.join(SCRIPT_DIR, "dummy_save.csv")
filedialog.askopenfilename = lambda *a, **k: ""

# Create screenshots directory
screenshots_dir = os.path.join(SCRIPT_DIR, "screenshots")
os.makedirs(screenshots_dir, exist_ok=True)

# Patch view classes to store reference on app instance
from registration import Registration
from personal import Personal
from files import Files
from accounts import Accounts
from reports import Reports
from materials import Materials

def patch_init(cls, name):
    orig = cls.__init__
    def new_init(self, app, *args, **kwargs):
        orig(self, app, *args, **kwargs)
        app.last_sub_instance = self
        print(f"Instantiated {name}")
    cls.__init__ = new_init

patch_init(Registration, "Registration")
patch_init(Personal, "Personal")
patch_init(Files, "Files")
patch_init(Accounts, "Accounts")
patch_init(Reports, "Reports")
patch_init(Materials, "Materials")

from Dental import dental

def run_screenshot_sequence(app):
    # Wait for the main window to be initialized and fully visible
    app.root.update()
    time.sleep(1)
    
    # Helper function to take screenshot
    def take_ss(filename):
        app.root.update()
        time.sleep(0.5)
        try:
            import win32gui
            import win32ui
            import win32con
            import ctypes
            from PIL import Image

            hwnd = app.root.winfo_id()
            toplevel_hwnd = None
            for widget in app.root.winfo_children():
                if isinstance(widget, tk.Toplevel) and widget.winfo_viewable():
                    toplevel_hwnd = widget.winfo_id()
                    break
            
            target_hwnd = toplevel_hwnd if toplevel_hwnd else hwnd
            left, top, right, bot = win32gui.GetWindowRect(target_hwnd)
            w = right - left
            h = bot - top
            if w <= 0 or h <= 0:
                w, h = 800, 600
                
            hwndDC = win32gui.GetWindowDC(target_hwnd)
            mfcDC  = win32ui.CreateDCFromHandle(hwndDC)
            saveDC = mfcDC.CreateCompatibleDC()
            
            saveBitMap = win32ui.CreateBitmap()
            saveBitMap.CreateCompatibleBitmap(mfcDC, w, h)
            saveDC.SelectObject(saveBitMap)
            
            result = ctypes.windll.user32.PrintWindow(target_hwnd, saveDC.GetSafeHdc(), 3)
            if not result:
                result = ctypes.windll.user32.PrintWindow(target_hwnd, saveDC.GetSafeHdc(), 0)
                
            bmpinfo = saveBitMap.GetInfo()
            bmpstr = saveBitMap.GetBitmapBits(True)
            
            img = Image.frombuffer(
                'RGB',
                (bmpinfo['bmWidth'], bmpinfo['bmHeight']),
                bmpstr, 'raw', 'BGRX', 0, 1
            )
            
            win32gui.DeleteObject(saveBitMap.GetHandle())
            saveDC.DeleteDC()
            mfcDC.DeleteDC()
            win32gui.ReleaseDC(target_hwnd, hwndDC)
        except Exception as e:
            print("GDI Grab failed, falling back to PIL ImageGrab:", e)
            try:
                img = ImageGrab.grab()
            except Exception as ex:
                print("PIL ImageGrab also failed:", ex)
                return

        img.save(os.path.join(screenshots_dir, filename))
        print(f"Saved: {filename}")
        
    def close_toplevels():
        for widget in app.root.winfo_children():
            if isinstance(widget, tk.Toplevel):
                widget.destroy()
        app.root.update()

    try:
        # 1. Main Dental page
        app.dental()
        take_ss("1_dental.png")
        
        # 2. Registration menu & sub-views
        app.registration()
        take_ss("2_registration_menu.png")
        
        if hasattr(app, 'last_sub_instance'):
            reg = app.last_sub_instance
            # Appointments
            reg.registration_workspace()
            take_ss("2a_registration_appointments.png")
            # Today's appointments
            reg.todayapp()
            take_ss("2b_registration_todays_appointments.png")
            close_toplevels()
            
        # 3. Files menu & sub-views
        app.files()
        take_ss("3_files_menu.png")
        if hasattr(app, 'last_sub_instance'):
            fl = app.last_sub_instance
            fl.patient_details()
            take_ss("3a_files_patient_details.png")
            
            fl.case_details()
            take_ss("3b_files_case_details.png")
            
            fl.patients_dues()
            take_ss("3c_files_patients_dues.png")
            close_toplevels()
            
        # 4. Personal menu & main sub-views
        app.personal()
        take_ss("4_personal_menu.png")
        if hasattr(app, 'last_sub_instance'):
            pers = app.last_sub_instance
            sub_views = [
                ("Doctors_Details", "4a_personal_doctors_details.png"),
                ("Letter_Pad", "4b_personal_letter_pad.png"),
                ("Plain_Priscription", "4c_personal_plain_prescription.png"),
                ("Change_Telephone", "4d_personal_change_telephone.png"),
                ("Fees_Details", "4e_personal_fees_details.png"),
                ("Add_New_Lab", "4f_personal_add_new_lab.png"),
                ("Shade_Details", "4g_personal_shade_details.png"),
                ("Lab_Payments", "4h_personal_lab_payments.png"),
                ("ID_Formats", "4i_personal_id_formats.png"),
                ("Settings", "4j_personal_settings.png"),
                ("Edit_Medicine", "4k_personal_edit_medicine.png"),
                ("Edit_Disease_Complaints", "4l_personal_edit_disease.png"),
                ("Doctors_Leave", "4m_personal_doctors_leave.png"),
                ("Clinic_Timing", "4n_personal_clinic_timing.png")
            ]
            for method_name, filename in sub_views:
                if hasattr(pers, method_name):
                    try:
                        getattr(pers, method_name)()
                        take_ss(filename)
                        close_toplevels()
                    except Exception as e:
                        print(f"Error viewing {method_name}: {e}")
                        close_toplevels()

        # 5. Materials menu & sub-views
        app.materials()
        take_ss("5_materials_menu.png")
        if hasattr(app, 'last_sub_instance'):
            mat = app.last_sub_instance
            mat.suppliers_register()
            take_ss("5a_materials_suppliers_register.png")
            close_toplevels()
            
            mat.stock_register()
            take_ss("5b_materials_stock_register.png")
            close_toplevels()
            
            mat.medicine_stock()
            take_ss("5c_materials_medicine_stock.png")
            close_toplevels()
            
        # 6. Accounts menu & sub-views
        app.accounts()
        take_ss("6_accounts_menu.png")
        if hasattr(app, 'last_sub_instance'):
            acc = app.last_sub_instance
            acc.receipts()
            take_ss("6a_accounts_receipts.png")
            
            acc.payments()
            take_ss("6b_accounts_payments.png")
            
            acc.journal()
            take_ss("6c_accounts_journal.png")
            
            acc.deposit()
            take_ss("6d_accounts_deposit.png")
            close_toplevels()
            
            acc.withdrawal()
            take_ss("6e_accounts_withdrawal.png")
            close_toplevels()
            
            acc.head()
            take_ss("6f_accounts_head.png")
            close_toplevels()
            
            acc.bank_list()
            take_ss("6g_accounts_bank_list.png")
            close_toplevels()
            
        # 7. Reports menu & sub-views
        app.reports()
        take_ss("7_reports_menu.png")
        if hasattr(app, 'last_sub_instance'):
            rep = app.last_sub_instance
            rep.receipts_list()
            take_ss("7a_reports_receipts_list.png")
            close_toplevels()
            
            rep.payments_list()
            take_ss("7b_reports_payments_list.png")
            close_toplevels()
            
            rep.cash_book()
            take_ss("7c_reports_cash_book.png")
            close_toplevels()
            
            rep.general_ledger()
            take_ss("7d_reports_general_ledger.png")
            close_toplevels()
            
        # 8. About us page
        app.aboutus()
        take_ss("8_about_us.png")
        
        # 9. Login screen
        app.log()
        take_ss("9_login.png")
        close_toplevels()

    except Exception as e:
        import traceback
        print("Error during capture sequence:")
        traceback.print_exc()
    finally:
        # Exit application
        app.root.destroy()

# Track the dental app instance globally
current_app = None
original_dental_init = dental.__init__
def patched_dental_init(self, *args, **kwargs):
    global current_app
    current_app = self
    original_dental_init(self, *args, **kwargs)
dental.__init__ = patched_dental_init

# Inject run_screenshot_sequence on mainloop
original_mainloop = tk.Tk.mainloop
def patched_mainloop(self, *args, **kwargs):
    self.after(500, lambda: run_screenshot_sequence(current_app))
    original_mainloop(self, *args, **kwargs)

tk.Tk.mainloop = patched_mainloop

if __name__ == "__main__":
    app_instance = dental()
