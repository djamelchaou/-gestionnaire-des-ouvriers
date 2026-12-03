
import os
import json
from datetime import date
from xml.sax.saxutils import escape

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


INSTALLATION_KEY = "JIMY2026"


TEXTS = {
    "en": {
        "title": "WORKERS MANAGEMENT",
        "manage": "Workers Management",
        "daily": "Daily Work Records",
        "advances": "Advances",
        "statement": "Worker Statement",
        "reports": "Monthly Reports",
        "name": "Worker Name",
        "wage": "Daily Wage",
        "add": "Add Worker",
        "workers": "Workers List",
        "delete": "Delete",
        "empty": "No workers registered",
        "error": "Enter valid information",
        "success": "Worker added successfully",
        "choose": "Choose a worker",
        "full": "Full day",
        "half": "Half day",
        "quarter": "Quarter day",
        "history": "Work History",
        "no_days": "No work days recorded",
        "saved": "Work day saved successfully",
        "date": "Date",
        "selected": "Selected worker",
        "advance_amount": "Advance amount",
        "save_advance": "Save Advance",
        "advance_history": "Advance History",
        "no_advances": "No advances recorded",
        "advance_saved": "Advance saved successfully",
        "other": "This feature will be added later",
        "choose_month": "Choose month",
        "total_days": "Total work wages",
        "total_advances": "Total advances",
        "balance": "Remaining balance",
        "work_details": "Work details",
        "advance_details": "Advance details",
        "no_records": "No records for this month",
        "back": "Back",
        "days_count": "Total work days",
        "export_pdf": "Export Statement PDF",
        "pdf_success": "PDF created successfully",
        "pdf_error": "PDF creation error",
        "worker": "Worker",
        "days": "Days",
        "wages": "Wages",
        "grand_total": "TOTAL",
        "open_worker": "Open worker account"
    },
    "fr": {
        "title": "GESTION DES OUVRIERS",
        "manage": "Gestion des ouvriers",
        "daily": "Journées de travail",
        "advances": "Avances",
        "statement": "Compte de l'ouvrier",
        "reports": "Rapports mensuels",
        "name": "Nom de l'ouvrier",
        "wage": "Salaire journalier",
        "add": "Ajouter un ouvrier",
        "workers": "Liste des ouvriers",
        "delete": "Supprimer",
        "empty": "Aucun ouvrier enregistré",
        "error": "Entrez des informations valides",
        "success": "Ouvrier ajouté avec succès",
        "choose": "Choisir un ouvrier",
        "full": "Journée complète",
        "half": "Demi-journée",
        "quarter": "Quart de journée",
        "history": "Historique du travail",
        "no_days": "Aucune journée enregistrée",
        "saved": "Journée enregistrée avec succès",
        "date": "Date",
        "selected": "Ouvrier sélectionné",
        "advance_amount": "Montant de l'avance",
        "save_advance": "Enregistrer l'avance",
        "advance_history": "Historique des avances",
        "no_advances": "Aucune avance enregistrée",
        "advance_saved": "Avance enregistrée avec succès",
        "other": "Cette fonction sera ajoutée plus tard",
        "choose_month": "Choisir le mois",
        "total_days": "Total des salaires",
        "total_advances": "Total des avances",
        "balance": "Solde restant",
        "work_details": "Détails du travail",
        "advance_details": "Détails des avances",
        "no_records": "Aucun enregistrement pour ce mois",
        "back": "Retour",
        "days_count": "Total des journées travaillées",
        "export_pdf": "Exporter le compte en PDF",
        "pdf_success": "PDF créé avec succès",
        "pdf_error": "Erreur de création PDF",
        "worker": "Ouvrier",
        "days": "Jours",
        "wages": "Salaires",
        "grand_total": "TOTAL",
        "open_worker": "Ouvrir le compte de l'ouvrier"
    },
    "tr": {
        "title": "İŞÇİ YÖNETİMİ",
        "manage": "İşçi Yönetimi",
        "daily": "Günlük Çalışma Kayıtları",
        "advances": "Avanslar",
        "statement": "İşçi Hesabı",
        "reports": "Aylık Raporlar",
        "name": "İşçinin Adı",
        "wage": "Günlük Ücret",
        "add": "İşçi Ekle",
        "workers": "İşçi Listesi",
        "delete": "Sil",
        "empty": "Henüz işçi kaydedilmedi",
        "error": "Geçerli bilgiler girin",
        "success": "İşçi başarıyla eklendi",
        "choose": "İşçi seçin",
        "full": "Tam gün",
        "half": "Yarım gün",
        "quarter": "Çeyrek gün",
        "history": "Çalışma Geçmişi",
        "no_days": "Henüz çalışma günü kaydedilmedi",
        "saved": "Çalışma günü kaydedildi",
        "date": "Tarih",
        "selected": "Seçilen işçi",
        "advance_amount": "Avans tutarı",
        "save_advance": "Avansı Kaydet",
        "advance_history": "Avans Geçmişi",
        "no_advances": "Henüz avans kaydedilmedi",
        "advance_saved": "Avans başarıyla kaydedildi",
        "other": "Bu özellik daha sonra eklenecek",
        "choose_month": "Ay seçin",
        "total_days": "Toplam çalışma ücreti",
        "total_advances": "Toplam avans",
        "balance": "Kalan bakiye",
        "work_details": "Çalışma detayları",
        "advance_details": "Avans detayları",
        "no_records": "Bu ay için kayıt bulunamadı",
        "back": "Geri",
        "days_count": "Toplam çalışma günü",
        "export_pdf": "Hesabı PDF olarak aktar",
        "pdf_success": "PDF başarıyla oluşturuldu",
        "pdf_error": "PDF oluşturma hatası",
        "worker": "İşçi",
        "days": "Gün",
        "wages": "Ücret",
        "grand_total": "TOPLAM",
        "open_worker": "İşçi hesabını aç"
    }
}


class WorkersApp(App):

    def build(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))

        self.data_file = os.path.join(
            self.base_dir, "workers_data.json"
        )

        self.activation_file = os.path.join(
            self.base_dir, "activation.json"
        )

        self.workers = self.load_workers()
        self.language = "en"
        self.selected_worker = None
        self.selected_month = date.today().strftime("%Y-%m")
        self.selected_report_month = self.selected_month
        self.statement_return_mode = "statement"

        for worker in self.workers:
            worker.setdefault("days", [])
            worker.setdefault("advances", [])

        self.root_box = BoxLayout(
            orientation="vertical",
            padding=dp(8),
            spacing=dp(6)
        )

        self.language_spinner = Spinner(
            text="English",
            values=("English", "Français", "Türkçe"),
            size_hint_y=None,
            height=dp(42)
        )
        self.language_spinner.bind(text=self.change_language)
        self.root_box.add_widget(self.language_spinner)

        self.title_label = Label(
            size_hint_y=None,
            height=dp(42),
            bold=True,
            font_size="20sp"
        )
        self.root_box.add_widget(self.title_label)

        nav = GridLayout(
            cols=2,
            size_hint_y=None,
            height=dp(150),
            spacing=dp(5)
        )

        self.manage_button = Button()
        self.manage_button.bind(on_press=self.show_management)

        self.daily_button = Button()
        self.daily_button.bind(on_press=self.show_daily)

        self.advance_button = Button()
        self.advance_button.bind(on_press=self.show_advances)

        self.statement_button = Button()
        self.statement_button.bind(on_press=self.show_statement)

        self.report_button = Button()
        self.report_button.bind(on_press=self.show_monthly_reports)

        for button in (
            self.manage_button,
            self.daily_button,
            self.advance_button,
            self.statement_button,
            self.report_button
        ):
            nav.add_widget(button)

        self.root_box.add_widget(nav)

        self.scroll = ScrollView(do_scroll_x=False)

        self.area = GridLayout(
            cols=1,
            spacing=dp(8),
            padding=dp(5),
            size_hint_y=None
        )
        self.area.bind(
            minimum_height=self.area.setter("height")
        )

        self.scroll.add_widget(self.area)
        self.root_box.add_widget(self.scroll)

        self.refresh_texts()

        if self.is_activated():
            return self.root_box

        return self.activation_screen()

    # ACTIVATION SYSTEM

    def is_activated(self):
        try:
            with open(
                self.activation_file, "r", encoding="utf-8"
            ) as file:
                data = json.load(file)

            return data.get("activated") is True

        except (FileNotFoundError, json.JSONDecodeError, OSError):
            return False

    def activation_screen(self):
        screen = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15)
        )

        screen.add_widget(Label(
            text="WORKERS MANAGEMENT",
            font_size="22sp",
            bold=True,
            size_hint_y=None,
            height=dp(65)
        ))

        screen.add_widget(Label(
            text="Enter your installation key",
            font_size="17sp",
            size_hint_y=None,
            height=dp(55)
        ))

        self.activation_input = TextInput(
            hint_text="Installation key",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=dp(50)
        )
        screen.add_widget(self.activation_input)

        activate_button = Button(
            text="ACTIVATE",
            size_hint_y=None,
            height=dp(52)
        )
        activate_button.bind(on_press=self.check_activation)
        screen.add_widget(activate_button)

        self.activation_message = Label(
            text="",
            size_hint_y=None,
            height=dp(55)
        )
        screen.add_widget(self.activation_message)

        return screen

    def check_activation(self, instance):
        entered_key = self.activation_input.text.strip()

        if entered_key != INSTALLATION_KEY:
            self.activation_message.text = "INVALID ACTIVATION KEY"
            self.activation_input.text = ""
            return

        try:
            with open(
                self.activation_file, "w", encoding="utf-8"
            ) as file:
                json.dump(
                    {"activated": True},
                    file
                )

            self.root.clear_widgets()
            self.root.add_widget(self.root_box)

        except OSError as error:
            self.activation_message.text = (
                "Activation save error: " + str(error)
            )

    # DATA

    def load_workers(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)
            return data if isinstance(data, list) else []
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_workers(self):
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(
                self.workers,
                file,
                ensure_ascii=False,
                indent=4
            )

    def change_language(self, spinner, value):
        languages = {
            "English": "en",
            "Français": "fr",
            "Türkçe": "tr"
        }
        self.language = languages[value]
        self.refresh_texts()
        self.area.clear_widgets()

    def refresh_texts(self):
        t = TEXTS[self.language]
        self.title_label.text = t["title"]
        self.manage_button.text = t["manage"]
        self.daily_button.text = t["daily"]
        self.advance_button.text = t["advances"]
        self.statement_button.text = t["statement"]
        self.report_button.text = t["reports"]

    def add_label(self, value, height=40):
        label = Label(
            text=str(value),
            size_hint_y=None,
            height=dp(height),
            halign="center",
            valign="middle"
        )
        label.bind(
            size=lambda obj, size:
            setattr(obj, "text_size", size)
        )
        self.area.add_widget(label)
        return label

    def add_back_button(self, callback):
        button = Button(
            text=TEXTS[self.language]["back"],
            size_hint_y=None,
            height=dp(45)
        )
        button.bind(on_press=callback)
        self.area.add_widget(button)

    # WORKERS MANAGEMENT

    def show_management(self, instance):
        self.area.clear_widgets()
        t = TEXTS[self.language]

        self.name_input = TextInput(
            hint_text=t["name"],
            multiline=False,
            size_hint_y=None,
            height=dp(45)
        )

        self.wage_input = TextInput(
            hint_text=t["wage"],
            multiline=False,
            input_filter="int",
            size_hint_y=None,
            height=dp(45)
        )

        add_button = Button(
            text=t["add"],
            size_hint_y=None,
            height=dp(48)
        )
        add_button.bind(on_press=self.add_worker)

        self.area.add_widget(self.name_input)
        self.area.add_widget(self.wage_input)
        self.area.add_widget(add_button)

        self.add_label(t["workers"])

        if not self.workers:
            self.add_label(t["empty"])

        for index, worker in enumerate(self.workers):
            row = BoxLayout(
                size_hint_y=None,
                height=dp(48),
                spacing=dp(5)
            )

            row.add_widget(
                Label(
                    text=f'{worker["name"]} - {worker["wage"]} TL'
                )
            )

            delete_button = Button(
                text=t["delete"],
                size_hint_x=0.3
            )
            delete_button.bind(
                on_press=lambda btn, i=index:
                self.delete_worker(i)
            )

            row.add_widget(delete_button)
            self.area.add_widget(row)

    def add_worker(self, instance):
        t = TEXTS[self.language]
        name = self.name_input.text.strip()
        wage_text = self.wage_input.text.strip()

        try:
            wage = int(wage_text)
            if not name or wage <= 0:
                raise ValueError
        except ValueError:
            self.message(t["error"])
            return

        self.workers.append({
            "name": name,
            "wage": wage,
            "days": [],
            "advances": []
        })

        self.save_workers()
        self.show_management(None)
        self.message(t["success"])

    def delete_worker(self, index):
        self.workers.pop(index)
        self.save_workers()
        self.show_management(None)

    # DAILY WORK

    def show_daily(self, instance):
        self.area.clear_widgets()
        self.selected_worker = None
        t = TEXTS[self.language]

        self.add_label(t["choose"])

        if not self.workers:
            self.add_label(t["empty"])
            return

        for index, worker in enumerate(self.workers):
            button = Button(
                text=f'{worker["name"]} ({worker["wage"]} TL)',
                size_hint_y=None,
                height=dp(48)
            )
            button.bind(
                on_press=lambda btn, i=index:
                self.select_daily_worker(i)
            )
            self.area.add_widget(button)

    def select_daily_worker(self, index):
        self.selected_worker = index
        self.show_daily_details()

    def show_daily_details(self):
        self.area.clear_widgets()
        t = TEXTS[self.language]
        worker = self.workers[self.selected_worker]

        self.add_label(f'{t["selected"]}: {worker["name"]}')
        self.add_label(f'{t["wage"]}: {worker["wage"]} TL')
        self.add_label(f'{t["date"]}: {date.today().isoformat()}')
        self.add_label(t["choose"])

        options = [
            (t["full"], 1),
            (t["half"], 0.5),
            (t["quarter"], 0.25)
        ]

        for label, fraction in options:
            button = Button(
                text=label,
                size_hint_y=None,
                height=dp(45)
            )
            button.bind(
                on_press=lambda btn, f=fraction:
                self.save_work_day(f)
            )
            self.area.add_widget(button)

        self.add_label(t["history"])

        records = worker.get("days", [])

        if not records:
            self.add_label(t["no_days"])
        else:
            for record in reversed(records):
                self.add_label(
                    f'{record["date"]} | '
                    f'{record["fraction"]} | '
                    f'{record["amount"]} TL',
                    42
                )

        back = Button(
            text=t["choose"],
            size_hint_y=None,
            height=dp(45)
        )
        back.bind(on_press=self.show_daily)
        self.area.add_widget(back)

    def save_work_day(self, fraction):
        worker = self.workers[self.selected_worker]
        amount = worker["wage"] * fraction

        worker.setdefault("days", []).append({
            "date": date.today().isoformat(),
            "fraction": fraction,
            "amount": amount
        })

        self.save_workers()
        self.show_daily_details()
        self.message(TEXTS[self.language]["saved"])

    # ADVANCES

    def show_advances(self, instance):
        self.area.clear_widgets()
        self.selected_worker = None
        t = TEXTS[self.language]

        self.add_label(t["choose"])

        if not self.workers:
            self.add_label(t["empty"])
            return

        for index, worker in enumerate(self.workers):
            button = Button(
                text=f'{worker["name"]} ({worker["wage"]} TL)',
                size_hint_y=None,
                height=dp(48)
            )
            button.bind(
                on_press=lambda btn, i=index:
                self.select_advance_worker(i)
            )
            self.area.add_widget(button)

    def select_advance_worker(self, index):
        self.selected_worker = index
        self.show_advance_details()

    def show_advance_details(self):
        self.area.clear_widgets()
        t = TEXTS[self.language]
        worker = self.workers[self.selected_worker]

        self.add_label(f'{t["selected"]}: {worker["name"]}')
        self.add_label(f'{t["date"]}: {date.today().isoformat()}')

        self.advance_input = TextInput(
            hint_text=t["advance_amount"],
            multiline=False,
            input_filter="int",
            size_hint_y=None,
            height=dp(48)
        )
        self.area.add_widget(self.advance_input)

        save_button = Button(
            text=t["save_advance"],
            size_hint_y=None,
            height=dp(48)
        )
        save_button.bind(on_press=self.save_advance)
        self.area.add_widget(save_button)

        self.add_label(t["advance_history"])

        records = worker.get("advances", [])

        if not records:
            self.add_label(t["no_advances"])
        else:
            for record in reversed(records):
                self.add_label(
                    f'{record["date"]} | {record["amount"]} TL',
                    42
                )

        back = Button(
            text=t["choose"],
            size_hint_y=None,
            height=dp(45)
        )
        back.bind(on_press=self.show_advances)
        self.area.add_widget(back)

    def save_advance(self, instance):
        t = TEXTS[self.language]
        amount_text = self.advance_input.text.strip()

        try:
            amount = int(amount_text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            self.message(t["error"])
            return

        worker = self.workers[self.selected_worker]

        worker.setdefault("advances", []).append({
            "date": date.today().isoformat(),
            "amount": amount
        })

        self.save_workers()
        self.show_advance_details()
        self.message(t["advance_saved"])

    # MONTHLY STATEMENT

    def show_statement(self, instance):
        self.area.clear_widgets()
        self.selected_worker = None
        self.statement_return_mode = "statement"
        t = TEXTS[self.language]

        self.add_label(t["choose"])

        if not self.workers:
            self.add_label(t["empty"])
            return

        for index, worker in enumerate(self.workers):
            button = Button(
                text=worker["name"],
                size_hint_y=None,
                height=dp(48)
            )
            button.bind(
                on_press=lambda btn, i=index:
                self.select_statement_worker(i)
            )
            self.area.add_widget(button)

    def select_statement_worker(self, index):
        self.selected_worker = index
        self.statement_return_mode = "statement"
        self.show_statement_details()

    def show_statement_details(self):
        self.area.clear_widgets()
        t = TEXTS[self.language]
        worker = self.workers[self.selected_worker]

        self.add_label(f'{t["selected"]}: {worker["name"]}')

        months = {
            date.today().strftime("%Y-%m"),
            self.selected_month
        }

        for record in worker.get("days", []):
            record_date = str(record.get("date", ""))
            if len(record_date) >= 7:
                months.add(record_date[:7])

        for record in worker.get("advances", []):
            record_date = str(record.get("date", ""))
            if len(record_date) >= 7:
                months.add(record_date[:7])

        month_values = sorted(months, reverse=True)

        if self.selected_month not in month_values:
            self.selected_month = month_values[0]

        self.add_label(t["choose_month"])

        self.month_spinner = Spinner(
            text=self.selected_month,
            values=tuple(month_values),
            size_hint_y=None,
            height=dp(48)
        )

        self.month_spinner.bind(
            text=self.change_statement_month
        )

        self.area.add_widget(self.month_spinner)

        self.display_monthly_account()

        if self.statement_return_mode == "reports":
            self.add_back_button(self.show_monthly_reports)
        else:
            self.add_back_button(self.show_statement)

    def change_statement_month(self, spinner, value):
        self.selected_month = value
        self.show_statement_details()

    def get_month_records(self):
        worker = self.workers[self.selected_worker]
        month = self.selected_month

        work_records = [
            record for record in worker.get("days", [])
            if str(record.get("date", "")).startswith(month)
        ]

        advance_records = [
            record for record in worker.get("advances", [])
            if str(record.get("date", "")).startswith(month)
        ]

        total_work = sum(
            float(record.get("amount", 0))
            for record in work_records
        )

        total_advances = sum(
            float(record.get("amount", 0))
            for record in advance_records
        )

        total_days = sum(
            float(record.get("fraction", 0))
            for record in work_records
        )

        balance = total_work - total_advances

        return (
            work_records,
            advance_records,
            total_work,
            total_advances,
            total_days,
            balance
        )

    def display_monthly_account(self):
        t = TEXTS[self.language]

        (
            work_records,
            advance_records,
            total_work,
            total_advances,
            total_days,
            balance
        ) = self.get_month_records()

        self.add_label(f'{t["days_count"]}: {total_days:g}')
        self.add_label(
            f'{t["total_days"]}: {total_work:g} TL',
            48
        )
        self.add_label(
            f'{t["total_advances"]}: {total_advances:g} TL',
            48
        )
        self.add_label(
            f'{t["balance"]}: {balance:g} TL',
            55
        )

        self.add_label(t["work_details"])

        if not work_records:
            self.add_label(t["no_records"])
        else:
            for record in sorted(
                work_records,
                key=lambda r: str(r.get("date", ""))
            ):
                self.add_label(
                    f'{record.get("date", "")} | '
                    f'{record.get("fraction", 0)} day | '
                    f'{record.get("amount", 0)} TL',
                    42
                )

        self.add_label(t["advance_details"])

        if not advance_records:
            self.add_label(t["no_records"])
        else:
            for record in sorted(
                advance_records,
                key=lambda r: str(r.get("date", ""))
            ):
                self.add_label(
                    f'{record.get("date", "")} | '
                    f'{record.get("amount", 0)} TL',
                    42
                )

        pdf_button = Button(
            text=t["export_pdf"],
            size_hint_y=None,
            height=dp(50)
        )
        pdf_button.bind(on_press=self.export_statement_pdf)
        self.area.add_widget(pdf_button)

    # MONTHLY REPORTS - ALL WORKERS

    def get_all_months(self):
        months = {date.today().strftime("%Y-%m")}

        for worker in self.workers:
            for record in worker.get("days", []):
                record_date = str(record.get("date", ""))
                if len(record_date) >= 7:
                    months.add(record_date[:7])

            for record in worker.get("advances", []):
                record_date = str(record.get("date", ""))
                if len(record_date) >= 7:
                    months.add(record_date[:7])

        return sorted(months, reverse=True)

    def get_worker_month_summary(self, worker, month):
        work_records = [
            record for record in worker.get("days", [])
            if str(record.get("date", "")).startswith(month)
        ]

        advance_records = [
            record for record in worker.get("advances", [])
            if str(record.get("date", "")).startswith(month)
        ]

        total_days = sum(
            float(record.get("fraction", 0))
            for record in work_records
        )

        total_wages = sum(
            float(record.get("amount", 0))
            for record in work_records
        )

        total_advances = sum(
            float(record.get("amount", 0))
            for record in advance_records
        )

        balance = total_wages - total_advances

        return total_days, total_wages, total_advances, balance

    def show_monthly_reports(self, instance=None):
        self.area.clear_widgets()
        t = TEXTS[self.language]

        self.add_label(t["reports"], 45)

        if not self.workers:
            self.add_label(t["empty"])
            return

        months = self.get_all_months()

        if self.selected_report_month not in months:
            self.selected_report_month = months[0]

        self.add_label(t["choose_month"])

        month_spinner = Spinner(
            text=self.selected_report_month,
            values=tuple(months),
            size_hint_y=None,
            height=dp(48)
        )

        month_spinner.bind(text=self.change_report_month)
        self.area.add_widget(month_spinner)

        self.add_label(
            f'{t["reports"]}: {self.selected_report_month}',
            45
        )

        header = GridLayout(
            cols=5,
            size_hint_y=None,
            height=dp(48),
            spacing=dp(2)
        )

        headers = [
            t["worker"],
            t["days"],
            t["wages"],
            t["total_advances"],
            t["balance"]
        ]

        for value in headers:
            header.add_widget(
                Label(
                    text=value,
                    bold=True,
                    font_size="10sp",
                    halign="center",
                    valign="middle"
                )
            )

        self.area.add_widget(header)

        grand_days = 0
        grand_wages = 0
        grand_advances = 0
        grand_balance = 0

        for index, worker in enumerate(self.workers):
            days, wages, advances, balance = (
                self.get_worker_month_summary(
                    worker,
                    self.selected_report_month
                )
            )

            grand_days += days
            grand_wages += wages
            grand_advances += advances
            grand_balance += balance

            row = GridLayout(
                cols=5,
                size_hint_y=None,
                height=dp(58),
                spacing=dp(2)
            )

            name_button = Button(
                text=str(worker["name"]),
                font_size="11sp",
                size_hint_x=1
            )
            name_button.bind(
                on_press=lambda btn, i=index:
                self.open_report_worker(i)
            )

            row.add_widget(name_button)

            row.add_widget(Label(
                text=f"{days:g}",
                font_size="11sp"
            ))

            row.add_widget(Label(
                text=f"{wages:g}",
                font_size="10sp"
            ))

            row.add_widget(Label(
                text=f"{advances:g}",
                font_size="10sp"
            ))

            row.add_widget(Label(
                text=f"{balance:g}",
                font_size="10sp"
            ))

            self.area.add_widget(row)

        self.add_label("------------------------------", 25)
        self.add_label(f'{t["grand_total"]}:', 38)
        self.add_label(f'{t["days"]}: {grand_days:g}', 38)
        self.add_label(
            f'{t["total_days"]}: {grand_wages:g} TL',
            38
        )
        self.add_label(
            f'{t["total_advances"]}: {grand_advances:g} TL',
            38
        )
        self.add_label(
            f'{t["balance"]}: {grand_balance:g} TL',
            45
        )

    def change_report_month(self, spinner, value):
        self.selected_report_month = value
        self.show_monthly_reports()

    def open_report_worker(self, index):
        self.selected_worker = index
        self.selected_month = self.selected_report_month
        self.statement_return_mode = "reports"
        self.show_statement_details()

    # EXPORT PDF

    def export_statement_pdf(self, instance):
        t = TEXTS[self.language]
        worker = self.workers[self.selected_worker]

        (
            work_records,
            advance_records,
            total_work,
            total_advances,
            total_days,
            balance
        ) = self.get_month_records()

        safe_name = "".join(
            c if c.isalnum() else "_"
            for c in worker["name"]
        )

        filename = (
            f"Statement_{safe_name}_{self.selected_month}.pdf"
        )

        filepath = os.path.join(
            self.base_dir,
            filename
        )

        styles = getSampleStyleSheet()
        story = []

        story.append(Paragraph(
            "WORKER MONTHLY STATEMENT",
            styles["Title"]
        ))

        story.append(Spacer(1, 15))

        story.append(Paragraph(
            "Worker: " + escape(str(worker["name"])),
            styles["Normal"]
        ))

        story.append(Paragraph(
            "Month: " + escape(self.selected_month),
            styles["Normal"]
        ))

        story.append(Spacer(1, 20))

        summary = [
            ["Description", "Amount"],
            ["Total work days", f"{total_days:g}"],
            ["Total work wages", f"{total_work:g} TL"],
            ["Total advances", f"{total_advances:g} TL"],
            ["Remaining balance", f"{balance:g} TL"]
        ]

        summary_table = Table(
            summary,
            colWidths=[260, 150]
        )

        summary_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("PADDING", (0, 0), (-1, -1), 8),
        ]))

        story.append(summary_table)
        story.append(Spacer(1, 20))

        story.append(Paragraph(
            "WORK DETAILS",
            styles["Heading2"]
        ))

        work_table = [
            ["Date", "Fraction", "Amount"]
        ]

        for record in work_records:
            work_table.append([
                str(record.get("date", "")),
                str(record.get("fraction", "")),
                f'{record.get("amount", 0)} TL'
            ])

        if len(work_table) == 1:
            work_table.append(["No records", "", ""])

        table = Table(work_table)

        table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("PADDING", (0, 0), (-1, -1), 7),
        ]))

        story.append(table)
        story.append(Spacer(1, 20))

        story.append(Paragraph(
            "ADVANCE DETAILS",
            styles["Heading2"]
        ))

        advance_table = [
            ["Date", "Amount"]
        ]

        for record in advance_records:
            advance_table.append([
                str(record.get("date", "")),
                f'{record.get("amount", 0)} TL'
            ])

        if len(advance_table) == 1:
            advance_table.append(["No records", ""])

        table = Table(advance_table)

        table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("PADDING", (0, 0), (-1, -1), 7),
        ]))

        story.append(table)

        try:
            document = SimpleDocTemplate(
                filepath,
                pagesize=A4
            )

            document.build(story)

            self.message(
                t["pdf_success"] + ":\n" + filepath
            )

        except Exception as error:
            self.message(
                t["pdf_error"] + ": " + str(error)
            )

    # MESSAGES

    def message(self, message):
        popup = Popup(
            title="Message",
            content=Label(text=message),
            size_hint=(0.9, 0.4)
        )
        popup.open()


if __name__ == "__main__":
    WorkersApp().run()
