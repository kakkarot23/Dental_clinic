# Dental Clinic Management System

A desktop-based dental clinic management application built with Python and Tkinter. It helps clinics manage patient registration, case details, prescriptions, materials, accounting, reports, and personal configuration from a single interface.

## Features

- Patient registration and appointment handling
- Files and case details management
- Doctor, lab, and prescription configuration
- Materials and stock management
- Receipts, payments, journal, bank, and ledger entries
- Reports for receipts, payments, cash book, and general ledger
- Login and about section for clinic administration

## Requirements

- Python 3.8+
- Tkinter (included with most Python installations)
- SQLite database support

## Getting Started

1. Clone the repository
2. Run the database initializer:
   ```bash
   python db_init.py
   ```
3. Launch the application:
   ```bash
   python Dental.py
   ```

## Screenshots

### Overview

![Dental Clinic Dashboard](screenshots/1_dental.png)

### Registration

![Registration Menu](screenshots/2_registration_menu.png)
![Registration Appointments](screenshots/2a_registration_appointments.png)
![Today’s Appointments](screenshots/2b_registration_todays_appointments.png)

### Files

![Files Menu](screenshots/3_files_menu.png)
![Patient Details](screenshots/3a_files_patient_details.png)
![Case Details](screenshots/3b_files_case_details.png)
![Patients Dues](screenshots/3c_files_patients_dues.png)

### Personal Settings

![Personal Menu](screenshots/4_personal_menu.png)
![Doctors Details](screenshots/4a_personal_doctors_details.png)
![Letter Pad](screenshots/4b_personal_letter_pad.png)
![Plain Prescription](screenshots/4c_personal_plain_prescription.png)
![Change Telephone](screenshots/4d_personal_change_telephone.png)
![Fees Details](screenshots/4e_personal_fees_details.png)
![Add New Lab](screenshots/4f_personal_add_new_lab.png)
![Shade Details](screenshots/4g_personal_shade_details.png)
![Lab Payments](screenshots/4h_personal_lab_payments.png)
![ID Formats](screenshots/4i_personal_id_formats.png)
![Settings](screenshots/4j_personal_settings.png)
![Edit Medicine](screenshots/4k_personal_edit_medicine.png)
![Edit Disease](screenshots/4l_personal_edit_disease.png)
![Doctors Leave](screenshots/4m_personal_doctors_leave.png)
![Clinic Timing](screenshots/4n_personal_clinic_timing.png)

### Materials

![Materials Menu](screenshots/5_materials_menu.png)
![Suppliers Register](screenshots/5a_materials_suppliers_register.png)
![Stock Register](screenshots/5b_materials_stock_register.png)
![Medicine Stock](screenshots/5c_materials_medicine_stock.png)

### Accounts

![Accounts Menu](screenshots/6_accounts_menu.png)
![Receipts](screenshots/6a_accounts_receipts.png)
![Payments](screenshots/6b_accounts_payments.png)
![Journal](screenshots/6c_accounts_journal.png)
![Deposit](screenshots/6d_accounts_deposit.png)
![Withdrawal](screenshots/6e_accounts_withdrawal.png)
![Head](screenshots/6f_accounts_head.png)
![Bank List](screenshots/6g_accounts_bank_list.png)

### Reports

![Reports Menu](screenshots/7_reports_menu.png)
![Receipts List](screenshots/7a_reports_receipts_list.png)
![Payments List](screenshots/7b_reports_payments_list.png)
![Cash Book](screenshots/7c_reports_cash_book.png)
![General Ledger](screenshots/7d_reports_general_ledger.png)

### Support Screens

![About Us](screenshots/8_about_us.png)
![Login](screenshots/9_login.png)

## Project Structure

- Dental.py: main application entry point
- Clinic/: modules for registration, files, personal, materials, accounts, reports, and other clinic features
- db_init.py: initializes the SQLite database
- screenshots/: project screenshots used for documentation

## License

This project is provided for educational and clinic-management purposes.
