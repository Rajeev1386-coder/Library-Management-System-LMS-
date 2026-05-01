import os
import random
import time
import datetime
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

try:
    import mysql.connector
except ImportError:
    import subprocess, sys
    root_temp = Tk(); root_temp.withdraw()
    messagebox.showinfo(
        "Installing Dependency",
        "mysql-connector-python not found.\nInstalling now, please wait..."
    )
    root_temp.destroy()
    subprocess.check_call([sys.executable, "-m", "pip", "install", "mysql-connector-python"])
    import mysql.connector


# ─────────────────────────────────────────────────────────────
#  DB HELPER  – one place to get a connection
# ─────────────────────────────────────────────────────────────
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Test@123",
        database="mydata"
    )


# ─────────────────────────────────────────────────────────────
#  CREATE TABLE IF NOT EXISTS  (run once at startup)
# ─────────────────────────────────────────────────────────────
def init_db():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS hospital (
                id               INT AUTO_INCREMENT PRIMARY KEY,
                Nameoftablets    VARCHAR(100),
                ref              VARCHAR(100),
                Dose             VARCHAR(100),
                NumberofTablets  VARCHAR(100),
                Lot              VARCHAR(100),
                Issuedate        VARCHAR(100),
                ExpDate          VARCHAR(100),
                DailyDose        VARCHAR(100),
                StorageAdvice    VARCHAR(200),
                nhsNumber        VARCHAR(100),
                PatientName      VARCHAR(150),
                DateOfBirth      VARCHAR(100),
                PatientAddress   VARCHAR(300),
                SideEffect       VARCHAR(200),
                FurtherInfo      VARCHAR(300),
                BloodPressure    VARCHAR(100),
                Medicine         VARCHAR(150),
                PatientId        VARCHAR(100),
                DrivingMachine   VARCHAR(200),
                HowToUse         VARCHAR(300)
            )
        """)
        conn.commit()
        conn.close()
    except Exception as e:
        messagebox.showerror("DB Init Error", str(e))


# ─────────────────────────────────────────────────────────────
#  MAIN APPLICATION CLASS
# ─────────────────────────────────────────────────────────────
class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        app_w = min(1540, screen_w - 20)
        app_h = min(830, screen_h - 60)
        self.root.geometry(f"{app_w}x{app_h}+0+0")
        self.root.configure(bg="#f0f4f8")

        # ── StringVars ──────────────────────────────────────
        self.Nameoftablets    = StringVar()
        self.ref              = StringVar()
        self.Dose             = StringVar()
        self.NoofTablets      = StringVar()
        self.NumberofTablets  = self.NoofTablets
        self.Lot              = StringVar()
        self.IssueDate        = StringVar()
        self.Issuedate        = self.IssueDate
        self.ExpDate          = StringVar()
        self.DailyDose        = StringVar()
        self.Dailydose        = self.DailyDose
        self.SideEffect       = StringVar()
        self.sideEffects      = self.SideEffect
        self.FurtherInformation = StringVar()
        self.BloodPressure    = StringVar()
        self.StorageAdvice    = StringVar()
        self.Medicine         = StringVar()
        self.DrivingUsingMachine = StringVar()
        self.HowToUseMedication  = StringVar()
        self.PatientId        = StringVar()
        self.NhsNumber        = StringVar()
        self.nhsNumber        = self.NhsNumber
        self.PatientName      = StringVar()
        self.DateOfBirth      = StringVar()
        self.DateofBirth      = self.DateOfBirth
        self.PatientAddress   = StringVar()
        self.search_var       = StringVar()

        # ── Layout constants ────────────────────────────────
        frame_w   = app_w - 10
        left_w    = int(frame_w * 0.67)
        right_w   = frame_w - left_w - 10
        top_y     = 130
        button_h  = 70
        details_h = 200
        bottom_m  = 10
        data_h    = max(280, app_h - top_y - button_h - details_h - bottom_m)
        button_y  = top_y + data_h
        details_y = button_y + button_h

        # ── Title ────────────────────────────────────────────
        lbltitle = Label(
            self.root, bd=20, relief=RIDGE,
            text="HOSPITAL MANAGEMENT SYSTEM",
            fg="white", bg="#1a73e8",
            font=("times new roman", 42, "bold")
        )
        lbltitle.pack(side=TOP, fill=X)

        # ── Data Frame ──────────────────────────────────────
        Dataframe = Frame(self.root, bd=20, relief=RIDGE, bg="#e8f0fe")
        Dataframe.place(x=0, y=top_y, width=frame_w, height=data_h)

        DataFrameLeft = LabelFrame(
            Dataframe, bd=10, relief=RIDGE, padx=10,
            font=("times new roman", 12, "bold"),
            text="Patient Information", bg="#e8f0fe", fg="#1a73e8"
        )
        DataFrameLeft.place(x=0, y=5, width=left_w, height=data_h - 50)

        DataFrameRight = LabelFrame(
            Dataframe, bd=10, relief=RIDGE, padx=10,
            font=("times new roman", 12, "bold"),
            text="Prescription Preview", bg="#e8f0fe", fg="#1a73e8"
        )
        DataFrameRight.place(x=left_w + 10, y=5, width=right_w, height=data_h - 50)

        # ── Button Frame ─────────────────────────────────────
        Buttonframe = Frame(self.root, bd=20, relief=RIDGE, bg="#1a73e8")
        Buttonframe.place(x=0, y=button_y, width=frame_w, height=button_h)

        # ── Details Frame ────────────────────────────────────
        Detailsframe = Frame(self.root, bd=20, relief=RIDGE, bg="#f0f4f8")
        Detailsframe.place(x=0, y=details_y, width=frame_w, height=details_h)

        # ════════════════════════════════════════════════════
        #  LEFT PANEL  –  Fields
        # ════════════════════════════════════════════════════
        fnt_lbl = ("arial", 11, "bold")
        fnt_ent = ("arial", 12, "bold")
        pad_y   = 5

        def lbl(parent, text, row, col):
            Label(parent, text=text, font=fnt_lbl, padx=4,
                  pady=pad_y, bg="#e8f0fe").grid(row=row, column=col, sticky=W)

        def ent(parent, var, row, col, w=33):
            e = Entry(parent, font=fnt_ent, textvariable=var, width=w,
                      relief=GROOVE, bd=2)
            e.grid(row=row, column=col, pady=2)
            return e

        # --- Column 0-1 (left half) ---
        lbl(DataFrameLeft, "Name of Tablet",     0, 0)
        comNametablet = ttk.Combobox(
            DataFrameLeft, textvariable=self.Nameoftablets,
            state="readonly", font=fnt_ent, width=32
        )
        comNametablet["values"] = (
            "Nice", "Corona Vaccine", "Acetaminophen",
            "Adderall", "Amlodipine", "Ativan",
            "Aspirin", "Ibuprofen", "Metformin", "Lisinopril"
        )
        comNametablet.current(0)
        comNametablet.grid(row=0, column=1, pady=2)

        lbl(DataFrameLeft, "Reference No:",   1, 0); ent(DataFrameLeft, self.ref,         1, 1)
        lbl(DataFrameLeft, "Dose:",           2, 0); ent(DataFrameLeft, self.Dose,        2, 1)
        lbl(DataFrameLeft, "No Of Tablets:", 3, 0); ent(DataFrameLeft, self.NoofTablets, 3, 1)
        lbl(DataFrameLeft, "Lot:",            4, 0); ent(DataFrameLeft, self.Lot,         4, 1)
        lbl(DataFrameLeft, "Issue Date:",     5, 0); ent(DataFrameLeft, self.IssueDate,   5, 1)
        lbl(DataFrameLeft, "Exp Date:",       6, 0); ent(DataFrameLeft, self.ExpDate,     6, 1)
        lbl(DataFrameLeft, "Daily Dose:",     7, 0); ent(DataFrameLeft, self.DailyDose,   7, 1)
        lbl(DataFrameLeft, "Side Effect:",    8, 0); ent(DataFrameLeft, self.SideEffect,  8, 1)

        # --- Column 2-3 (right half) ---
        lbl(DataFrameLeft, "Further Info:",    0, 2); ent(DataFrameLeft, self.FurtherInformation, 0, 3)
        lbl(DataFrameLeft, "Blood Pressure:",  1, 2); ent(DataFrameLeft, self.BloodPressure,       1, 3)
        lbl(DataFrameLeft, "Storage Advice:",  2, 2); ent(DataFrameLeft, self.StorageAdvice,       2, 3)
        lbl(DataFrameLeft, "Medication:",      3, 2); ent(DataFrameLeft, self.Medicine,            3, 3)
        lbl(DataFrameLeft, "Patient Id:",      4, 2); ent(DataFrameLeft, self.PatientId,           4, 3)
        lbl(DataFrameLeft, "NHS Number:",      5, 2); ent(DataFrameLeft, self.NhsNumber,           5, 3)
        lbl(DataFrameLeft, "Patient Name:",    6, 2); ent(DataFrameLeft, self.PatientName,         6, 3)
        lbl(DataFrameLeft, "Date Of Birth:",   7, 2); ent(DataFrameLeft, self.DateOfBirth,         7, 3)
        lbl(DataFrameLeft, "Patient Address:", 8, 2); ent(DataFrameLeft, self.PatientAddress,      8, 3)

        # ════════════════════════════════════════════════════
        #  RIGHT PANEL – Prescription Text Box
        # ════════════════════════════════════════════════════
        self.txtPrescription = Text(
            DataFrameRight, font=("Courier", 11),
            width=45, height=16, padx=6, pady=6,
            relief=GROOVE, bd=2, bg="#fffde7"
        )
        self.txtPrescription.grid(row=0, column=0, padx=5, pady=5)

        btn_print = Button(
            DataFrameRight, text="🖨  Print Preview",
            bg="#ff9800", fg="white",
            font=("arial", 11, "bold"),
            command=self.show_print_preview
        )
        btn_print.grid(row=1, column=0, pady=4, sticky="ew", padx=5)

        # ════════════════════════════════════════════════════
        #  BUTTONS
        # ════════════════════════════════════════════════════
        for col in range(6):
            Buttonframe.grid_columnconfigure(col, weight=1, uniform="btn")

        btn_cfg = dict(bg="#ffffff", fg="#1a73e8",
                       font=("arial", 11, "bold"), padx=4, pady=4,
                       relief=RAISED, bd=2, cursor="hand2")

        Button(Buttonframe, text="📋 Prescription",
               command=self.generate_prescription, **btn_cfg
               ).grid(row=0, column=0, padx=3, sticky="ew")

        Button(Buttonframe, text="💾 Save Record",
               command=self.insert_prescription_data, **btn_cfg
               ).grid(row=0, column=1, padx=3, sticky="ew")

        Button(Buttonframe, text="✏ Update",
               command=self.update_data, **btn_cfg
               ).grid(row=0, column=2, padx=3, sticky="ew")

        Button(Buttonframe, text="🗑 Delete",
               command=self.delete_data, **btn_cfg
               ).grid(row=0, column=3, padx=3, sticky="ew")

        Button(Buttonframe, text="🔄 Clear",
               command=self.clear_fields, **btn_cfg
               ).grid(row=0, column=4, padx=3, sticky="ew")

        Button(Buttonframe, text="❌ Exit",
               command=self.root.destroy, **btn_cfg
               ).grid(row=0, column=5, padx=3, sticky="ew")

        # ════════════════════════════════════════════════════
        #  SEARCH BAR (above table)
        # ════════════════════════════════════════════════════
        search_frame = Frame(Detailsframe, bg="#f0f4f8")
        search_frame.pack(side=TOP, fill=X, padx=5, pady=4)

        Label(search_frame, text="🔍 Search (Name/NHS/Ref):",
              font=("arial", 11, "bold"), bg="#f0f4f8"
              ).pack(side=LEFT, padx=5)

        Entry(search_frame, textvariable=self.search_var,
              font=("arial", 11), width=30, relief=GROOVE, bd=2
              ).pack(side=LEFT, padx=4)

        Button(search_frame, text="Search",
               bg="#1a73e8", fg="white",
               font=("arial", 10, "bold"),
               command=self.search_data
               ).pack(side=LEFT, padx=4)

        Button(search_frame, text="Show All",
               bg="#34a853", fg="white",
               font=("arial", 10, "bold"),
               command=self.fetch_data
               ).pack(side=LEFT, padx=4)

        # ════════════════════════════════════════════════════
        #  TABLE  (Treeview)
        # ════════════════════════════════════════════════════
        table_frame = Frame(Detailsframe, bg="#f0f4f8")
        table_frame.pack(fill=BOTH, expand=1)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        cols = (
            "id", "nameoftablet", "ref", "dose", "nooftablets",
            "lot", "issuedate", "expdate", "dailydose", "sidefx",
            "storage", "nhsnumber", "pname", "dob", "address",
            "furinfo", "bp", "medicine", "patid"
        )
        self.hospital_table = ttk.Treeview(
            table_frame, columns=cols,
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT,  fill=Y)
        scroll_x.config(command=self.hospital_table.xview)
        scroll_y.config(command=self.hospital_table.yview)

        headings = {
            "id": "ID", "nameoftablet": "Tablet Name", "ref": "Ref No.",
            "dose": "Dose", "nooftablets": "Tablets", "lot": "Lot",
            "issuedate": "Issue Date", "expdate": "Exp Date",
            "dailydose": "Daily Dose", "sidefx": "Side Effect",
            "storage": "Storage", "nhsnumber": "NHS No.", "pname": "Patient",
            "dob": "DOB", "address": "Address", "furinfo": "Further Info",
            "bp": "Blood Pressure", "medicine": "Medicine", "patid": "Patient ID"
        }
        for c, h in headings.items():
            self.hospital_table.heading(c, text=h)
            self.hospital_table.column(c, width=110, anchor=CENTER)

        self.hospital_table["show"] = "headings"
        self.hospital_table.pack(fill=BOTH, expand=1)
        self.hospital_table.bind("<ButtonRelease-1>", self.get_cursor)

        # Style table
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
            rowheight=28,
            font=("arial", 10),
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground="#212121"
        )
        style.configure("Treeview.Heading",
            font=("arial", 11, "bold"),
            background="#1a73e8",
            foreground="white",
            relief="flat",
            padding=6
        )
        style.map("Treeview",
            background=[("selected", "#1a73e8")],
            foreground=[("selected", "white")]
        )
        style.map("Treeview.Heading",
            background=[("active", "#1558b0")],
            foreground=[("active", "white")]
        )
        self.hospital_table.tag_configure("oddrow",  background="#e8f0fe")
        self.hospital_table.tag_configure("evenrow", background="#ffffff")

        # Disable tooltip/column name on hover
        def disable_heading_tooltip(event):
            return "break"
        self.hospital_table.bind("<Motion>", disable_heading_tooltip)

        # Load existing records
        self.fetch_data()

    # ════════════════════════════════════════════════════════
    #  GENERATE PRESCRIPTION  (fills the right-panel text box)
    # ════════════════════════════════════════════════════════
    def generate_prescription(self):
        if not self.PatientName.get() or not self.ref.get():
            messagebox.showwarning("Warning", "Please fill Patient Name and Reference No. first.")
            return

        now = datetime.datetime.now().strftime("%d-%m-%Y  %H:%M")
        rx = (
            "=" * 44 + "\n"
            "        HOSPITAL MANAGEMENT SYSTEM\n"
            "           PRESCRIPTION SLIP\n"
            "=" * 44 + "\n"
            f"  Date       : {now}\n"
            f"  Ref No.    : {self.ref.get()}\n"
            "-" * 44 + "\n"
            "  PATIENT DETAILS\n"
            "-" * 44 + "\n"
            f"  Name       : {self.PatientName.get()}\n"
            f"  DOB        : {self.DateOfBirth.get()}\n"
            f"  NHS No.    : {self.NhsNumber.get()}\n"
            f"  Patient ID : {self.PatientId.get()}\n"
            f"  Address    : {self.PatientAddress.get()}\n"
            f"  Blood Pres.: {self.BloodPressure.get()}\n"
            "-" * 44 + "\n"
            "  MEDICATION\n"
            "-" * 44 + "\n"
            f"  Tablet     : {self.Nameoftablets.get()}\n"
            f"  Dose       : {self.Dose.get()}\n"
            f"  Daily Dose : {self.DailyDose.get()}\n"
            f"  Tablets    : {self.NoofTablets.get()}\n"
            f"  Lot        : {self.Lot.get()}\n"
            f"  Issue Date : {self.IssueDate.get()}\n"
            f"  Exp Date   : {self.ExpDate.get()}\n"
            f"  Medicine   : {self.Medicine.get()}\n"
            f"  Storage    : {self.StorageAdvice.get()}\n"
            "-" * 44 + "\n"
            "  ADDITIONAL INFO\n"
            "-" * 44 + "\n"
            f"  Side Fx    : {self.SideEffect.get()}\n"
            f"  Further    : {self.FurtherInformation.get()}\n"
            "=" * 44 + "\n"
            "  Doctor's Signature: ________________\n"
            "=" * 44 + "\n"
        )
        self.txtPrescription.delete("1.0", END)
        self.txtPrescription.insert(END, rx)

    # ════════════════════════════════════════════════════════
    #  PRINT PREVIEW  (opens a Toplevel window)
    # ════════════════════════════════════════════════════════
    def show_print_preview(self):
        content = self.txtPrescription.get("1.0", END).strip()
        if not content:
            messagebox.showwarning("Empty", "Generate a prescription first.")
            return

        win = Toplevel(self.root)
        win.title("Print Preview")
        win.geometry("500x620+400+80")
        win.configure(bg="white")

        Label(win, text="PRESCRIPTION PRINT PREVIEW",
              font=("arial", 13, "bold"), bg="#1a73e8", fg="white"
              ).pack(fill=X, pady=4)

        txt = Text(win, font=("Courier", 11), padx=10, pady=10,
                   relief=FLAT, bg="white")
        txt.pack(fill=BOTH, expand=1, padx=10, pady=6)
        txt.insert(END, content)
        txt.config(state=DISABLED)

        Button(win, text="Close", bg="#e53935", fg="white",
               font=("arial", 11, "bold"),
               command=win.destroy
               ).pack(pady=8)

    # ════════════════════════════════════════════════════════
    #  INSERT  (Save Record)
    # ════════════════════════════════════════════════════════
    def insert_prescription_data(self):
        if not self.Nameoftablets.get() or not self.ref.get():
            messagebox.showerror("Error", "Tablet Name and Reference No. are required.")
            return
        try:
            conn = get_connection()
            cur  = conn.cursor()
            cur.execute("""
                INSERT INTO hospital (
                    Nameoftablets, ref, Dose, NumberofTablets, Lot,
                    Issuedate, ExpDate, DailyDose, StorageAdvice,
                    nhsNumber, PatientName, DateOfBirth, PatientAddress,
                    SideEffect, FurtherInfo, BloodPressure, Medicine,
                    PatientId
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                self.Nameoftablets.get(), self.ref.get(),
                self.Dose.get(), self.NoofTablets.get(), self.Lot.get(),
                self.IssueDate.get(), self.ExpDate.get(), self.DailyDose.get(),
                self.StorageAdvice.get(), self.NhsNumber.get(),
                self.PatientName.get(), self.DateOfBirth.get(),
                self.PatientAddress.get(), self.SideEffect.get(),
                self.FurtherInformation.get(), self.BloodPressure.get(),
                self.Medicine.get(), self.PatientId.get()
            ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "✅ Record saved successfully!")
            self.fetch_data()
            self.generate_prescription()
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    # ════════════════════════════════════════════════════════
    #  FETCH ALL  (populate table)
    # ════════════════════════════════════════════════════════
    def fetch_data(self):
        try:
            conn = get_connection()
            cur  = conn.cursor()
            cur.execute("""
                SELECT id, Nameoftablets, ref, Dose, NumberofTablets, Lot,
                       Issuedate, ExpDate, DailyDose, SideEffect, StorageAdvice,
                       nhsNumber, PatientName, DateOfBirth, PatientAddress,
                       FurtherInfo, BloodPressure, Medicine, PatientId
                FROM hospital ORDER BY id DESC
            """)
            rows = cur.fetchall()
            conn.close()
            self._populate_table(rows)
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    def _populate_table(self, rows):
        self.hospital_table.delete(*self.hospital_table.get_children())
        for i, row in enumerate(rows):
            tag = "oddrow" if i % 2 == 0 else "evenrow"
            self.hospital_table.insert("", END, values=row, tags=(tag,))

    # ════════════════════════════════════════════════════════
    #  SEARCH
    # ════════════════════════════════════════════════════════
    def search_data(self):
        term = self.search_var.get().strip()
        if not term:
            self.fetch_data()
            return
        try:
            conn = get_connection()
            cur  = conn.cursor()
            like = f"%{term}%"
            cur.execute("""
                SELECT id, Nameoftablets, ref, Dose, NumberofTablets, Lot,
                       Issuedate, ExpDate, DailyDose, SideEffect, StorageAdvice,
                       nhsNumber, PatientName, DateOfBirth, PatientAddress,
                       FurtherInfo, BloodPressure, Medicine, PatientId
                FROM hospital
                WHERE PatientName LIKE %s
                   OR nhsNumber   LIKE %s
                   OR ref         LIKE %s
                ORDER BY id DESC
            """, (like, like, like))
            rows = cur.fetchall()
            conn.close()
            self._populate_table(rows)
            if not rows:
                messagebox.showinfo("Search", "No records found.")
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    # ════════════════════════════════════════════════════════
    #  GET CURSOR  (click row → populate fields)
    # ════════════════════════════════════════════════════════
    def get_cursor(self, event):
        selected = self.hospital_table.focus()
        if not selected:
            return
        values = self.hospital_table.item(selected, "values")
        if not values:
            return
        # values order matches SELECT above
        (self._selected_id,
         nametab, ref, dose, notabs, lot,
         issdate, expdate, ddose, sidefx, storage,
         nhs, pname, dob, addr,
         furinfo, bp, med, patid) = values

        self.Nameoftablets.set(nametab)
        self.ref.set(ref)
        self.Dose.set(dose)
        self.NoofTablets.set(notabs)
        self.Lot.set(lot)
        self.IssueDate.set(issdate)
        self.ExpDate.set(expdate)
        self.DailyDose.set(ddose)
        self.SideEffect.set(sidefx)
        self.StorageAdvice.set(storage)
        self.NhsNumber.set(nhs)
        self.PatientName.set(pname)
        self.DateOfBirth.set(dob)
        self.PatientAddress.set(addr)
        self.FurtherInformation.set(furinfo)
        self.BloodPressure.set(bp)
        self.Medicine.set(med)
        self.PatientId.set(patid)

    # ════════════════════════════════════════════════════════
    #  UPDATE
    # ════════════════════════════════════════════════════════
    def update_data(self):
        if not hasattr(self, "_selected_id") or not self._selected_id:
            messagebox.showwarning("Update", "Please select a record from the table first.")
            return
        try:
            conn = get_connection()
            cur  = conn.cursor()
            cur.execute("""
                UPDATE hospital SET
                    Nameoftablets=%s, ref=%s, Dose=%s, NumberofTablets=%s, Lot=%s,
                    Issuedate=%s, ExpDate=%s, DailyDose=%s, StorageAdvice=%s,
                    nhsNumber=%s, PatientName=%s, DateOfBirth=%s, PatientAddress=%s,
                    SideEffect=%s, FurtherInfo=%s, BloodPressure=%s, Medicine=%s, PatientId=%s
                WHERE id=%s
            """, (
                self.Nameoftablets.get(), self.ref.get(),
                self.Dose.get(), self.NoofTablets.get(), self.Lot.get(),
                self.IssueDate.get(), self.ExpDate.get(), self.DailyDose.get(),
                self.StorageAdvice.get(), self.NhsNumber.get(),
                self.PatientName.get(), self.DateOfBirth.get(),
                self.PatientAddress.get(), self.SideEffect.get(),
                self.FurtherInformation.get(), self.BloodPressure.get(),
                self.Medicine.get(), self.PatientId.get(),
                self._selected_id
            ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Updated", "✅ Record updated successfully!")
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    # ════════════════════════════════════════════════════════
    #  DELETE
    # ════════════════════════════════════════════════════════
    def delete_data(self):
        if not hasattr(self, "_selected_id") or not self._selected_id:
            messagebox.showwarning("Delete", "Please select a record from the table first.")
            return
        if not messagebox.askyesno("Confirm Delete",
                                   f"Delete record ID {self._selected_id}? This cannot be undone."):
            return
        try:
            conn = get_connection()
            cur  = conn.cursor()
            cur.execute("DELETE FROM hospital WHERE id=%s", (self._selected_id,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Deleted", "🗑 Record deleted successfully.")
            self.clear_fields()
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("DB Error", str(e))

    # ════════════════════════════════════════════════════════
    #  CLEAR ALL FIELDS
    # ════════════════════════════════════════════════════════
    def clear_fields(self):
        for var in [
            self.ref, self.Dose, self.NoofTablets, self.Lot,
            self.IssueDate, self.ExpDate, self.DailyDose, self.SideEffect,
            self.FurtherInformation, self.BloodPressure, self.StorageAdvice,
            self.Medicine, self.PatientId, self.NhsNumber, self.PatientName,
            self.DateOfBirth, self.PatientAddress, self.search_var
        ]:
            var.set("")
        self.Nameoftablets.set("Nice")
        self.txtPrescription.delete("1.0", END)
        self._selected_id = None


# ─────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    init_db()          # create table if it doesn't exist
    root = Tk()
    ob   = Hospital(root)
    root.mainloop()
