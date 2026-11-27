import os
import re
import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# Correspondance des jours et mois en français
DAYS_FR = ["LUN", "MAR", "MER", "JEU", "VEN", "SAM", "DIM"]
MONTHS_FR = ["JAN", "FÉV", "MAR", "AVR", "MAI", "JUIN", "JUIL", "AOÛT", "SEP", "OCT", "NOV", "DÉC"]

class AgendaManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestionnaire d'Agenda - Orchestre Henri IV")
        self.root.geometry("680x750")
        self.root.resizable(True, True)

        # Style TTK
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.create_widgets()

    def create_widgets(self):
        # En-tête
        header_frame = ttk.Frame(self.root, padding="15")
        header_frame.pack(fill="x")
        
        title_label = ttk.Label(
            header_frame, 
            text="🎻 Ajout d'Événement à programme.html", 
            font=("Helvetica", 16, "bold")
        )
        title_label.pack(anchor="w")

        # Formulaire
        form_frame = ttk.LabelFrame(self.root, text=" Informations de l'événement ", padding="15")
        form_frame.pack(fill="x", padx=15, pady=10)

        # 1. Type d'événement
        ttk.Label(form_frame, text="Type d'événement :", font=("Helvetica", 10, "bold")).grid(row=0, column=0, sticky="w", pady=5)
        self.type_var = tk.StringVar(value="repetition")
        
        type_subframe = ttk.Frame(form_frame)
        type_subframe.grid(row=0, column=1, sticky="w", pady=5)
        
        ttk.Radiobutton(type_subframe, text="🎻 Répétition", value="repetition", variable=self.type_var, command=self.on_type_change).pack(side="left", padx=(0, 15))
        ttk.Radiobutton(type_subframe, text="🎺 Concert", value="concert", variable=self.type_var, command=self.on_type_change).pack(side="left")

        # 2. Titre
        ttk.Label(form_frame, text="Titre de l'événement :", font=("Helvetica", 10, "bold")).grid(row=1, column=0, sticky="w", pady=5)
        self.title_entry = ttk.Entry(form_frame, width=45)
        self.title_entry.insert(0, "Répétition Mensuelle - Beethoven")
        self.title_entry.grid(row=1, column=1, sticky="w", pady=5)

        # 3. Badge / Catégorie
        ttk.Label(form_frame, text="Texte du badge :").grid(row=2, column=0, sticky="w", pady=5)
        self.badge_entry = ttk.Entry(form_frame, width=30)
        self.badge_entry.insert(0, "Répétition")
        self.badge_entry.grid(row=2, column=1, sticky="w", pady=5)

        # 4. Date
        ttk.Label(form_frame, text="Date (JJ/MM/AAAA) :", font=("Helvetica", 10, "bold")).grid(row=3, column=0, sticky="w", pady=5)
        date_subframe = ttk.Frame(form_frame)
        date_subframe.grid(row=3, column=1, sticky="w", pady=5)

        today = datetime.date.today()
        self.day_spin = ttk.Spinbox(date_subframe, from_=1, to=31, width=4, format="%02.0f")
        self.day_spin.set(f"{today.day:02d}")
        self.day_spin.pack(side="left", padx=(0, 5))

        self.month_spin = ttk.Spinbox(date_subframe, from_=1, to=12, width=4, format="%02.0f")
        self.month_spin.set(f"{today.month:02d}")
        self.month_spin.pack(side="left", padx=(0, 5))

        self.year_spin = ttk.Spinbox(date_subframe, from_=2024, to=2030, width=6)
        self.year_spin.set(str(today.year))
        self.year_spin.pack(side="left")

        # 5. Horaires
        ttk.Label(form_frame, text="Horaires (Début - Fin) :").grid(row=4, column=0, sticky="w", pady=5)
        time_subframe = ttk.Frame(form_frame)
        time_subframe.grid(row=4, column=1, sticky="w", pady=5)

        self.start_time_entry = ttk.Entry(time_subframe, width=8)
        self.start_time_entry.insert(0, "10:00")
        self.start_time_entry.pack(side="left")

        ttk.Label(time_subframe, text=" à ").pack(side="left")

        self.end_time_entry = ttk.Entry(time_subframe, width=8)
        self.end_time_entry.insert(0, "13:00")
        self.end_time_entry.pack(side="left")

        # 6. Lieu
        ttk.Label(form_frame, text="Lieu :").grid(row=5, column=0, sticky="w", pady=5)
        self.location_entry = ttk.Entry(form_frame, width=45)
        self.location_entry.insert(0, "Lycée Henri IV, Paris")
        self.location_entry.grid(row=5, column=1, sticky="w", pady=5)

        # 7. Description ICS
        ttk.Label(form_frame, text="Description (pour calendrier) :").grid(row=6, column=0, sticky="w", pady=5)
        self.desc_entry = ttk.Entry(form_frame, width=45)
        self.desc_entry.insert(0, "Répétition de l'Orchestre Symphonique")
        self.desc_entry.grid(row=6, column=1, sticky="w", pady=5)

        # Zone d'aperçu du code HTML
        preview_frame = ttk.LabelFrame(self.root, text=" Aperçu du code HTML généré ", padding="10")
        preview_frame.pack(fill="both", expand=True, padx=15, pady=5)

        self.preview_text = tk.Text(preview_frame, height=8, font=("Consolas", 9), wrap="none")
        self.preview_text.pack(fill="both", expand=True)

        # Boutons d'action
        btn_frame = ttk.Frame(self.root, padding="15")
        btn_frame.pack(fill="x")

        btn_gen = ttk.Button(btn_frame, text="👁️ Générer l'aperçu", command=self.generate_html)
        btn_gen.pack(side="left", padx=5)

        btn_copy = ttk.Button(btn_frame, text="📋 Copier le HTML", command=self.copy_to_clipboard)
        btn_copy.pack(side="left", padx=5)

        btn_save = ttk.Button(btn_frame, text="💾 Insérer dans programme.html", command=self.insert_into_file)
        btn_save.pack(side="right", padx=5)

        # Génération initiale
        self.generate_html()

    def on_type_change(self):
        """Ajuste les valeurs par défaut selon qu'il s'agit d'un concert ou d'une répétition."""
        event_type = self.type_var.get()
        if event_type == "concert":
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, "Concert Symphonique")
            self.badge_entry.delete(0, tk.END)
            self.badge_entry.insert(0, "🎺 Concert")
            self.start_time_entry.delete(0, tk.END)
            self.start_time_entry.insert(0, "20:00")
            self.end_time_entry.delete(0, tk.END)
            self.end_time_entry.insert(0, "22:00")
            self.location_entry.delete(0, tk.END)
            self.location_entry.insert(0, "Chapelle du Lycée Henri IV, 23 rue Clovis 75005 Paris")
        else:
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, "Répétition Mensuelle")
            self.badge_entry.delete(0, tk.END)
            self.badge_entry.insert(0, "Répétition")
            self.start_time_entry.delete(0, tk.END)
            self.start_time_entry.insert(0, "10:00")
            self.end_time_entry.delete(0, tk.END)
            self.end_time_entry.insert(0, "13:00")
            self.location_entry.delete(0, tk.END)
            self.location_entry.insert(0, "Lycée Henri IV, Paris")

        self.generate_html()

    def get_parsed_date(self):
        try:
            day = int(self.day_spin.get())
            month = int(self.month_spin.get())
            year = int(self.year_spin.get())
            return datetime.date(year, month, day)
        except ValueError:
            messagebox.showerror("Erreur de date", "Veuillez entrer une date valide (ex: 15/10/2026).")
            return None

    def build_event_html(self):
        date_obj = self.get_parsed_date()
        if not date_obj:
            return ""

        event_type = self.type_var.get()
        title = self.title_entry.get().strip()
        badge = self.badge_entry.get().strip()
        start_t = self.start_time_entry.get().strip()
        end_t = self.end_time_entry.get().strip()
        location = self.location_entry.get().strip()
        desc = self.desc_entry.get().strip()

        # Éléments de date
        day_str = f"{date_obj.day:02d}"
        month_str = MONTHS_FR[date_obj.month - 1]
        weekday_str = DAYS_FR[date_obj.weekday()]
        year_str = str(date_obj.year)

        # Iso timestamps
        iso_start = f"{year_str}-{date_obj.month:02d}-{day_str}T{start_t}:00"
        iso_end = f"{year_str}-{date_obj.month:02d}-{day_str}T{end_t}:00"

        # Style selon type
        if event_type == "concert":
            border_style = 'border-left: 5px solid #c5a059;'
            date_box_style = 'background: #fdf8ed; border: 1px solid #c5a059; padding: 0.8rem 1.2rem; border-radius: 6px; text-align: center; min-width: 90px;'
            badge_style = 'background: #fef3c7; color: #92400e; font-size: 0.75rem; font-weight: 700; padding: 0.2rem 0.6rem; border-radius: 12px; margin-bottom: 0.4rem;'
            btn_class = 'btn btn-primary'
            btn_label = '📅 Ajouter au Calendrier'
            shadow = 'box-shadow: 0 4px 12px rgba(0,0,0,0.08);'
        else:
            border_style = ''
            date_box_style = 'background: #f4f0eb; padding: 0.8rem 1.2rem; border-radius: 6px; text-align: center; min-width: 90px;'
            badge_style = 'background: #eef2ff; color: #3730a3; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.6rem; border-radius: 12px; margin-bottom: 0.4rem;'
            btn_class = 'btn btn-outline'
            btn_label = '📅 Ajouter'
            shadow = 'box-shadow: 0 2px 8px rgba(0,0,0,0.06);'

        title_escaped = title.replace("'", "\\'")
        location_escaped = location.replace("'", "\\'")
        desc_escaped = desc.replace("'", "\\'")

        # Génération du bloc HTML
        html_code = f"""        <!-- Événement : {title} -->
        <div class="agenda-item {event_type}" data-type="{event_type}" data-date="{iso_start}" style="background: #fff; {border_style} border-radius: 8px; padding: 1.2rem 1.5rem; {shadow} display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
          <div style="display: flex; align-items: center; gap: 1.5rem;">
            <div style="{date_box_style}">
              <span style="display: block; font-size: 0.8rem; font-weight: 700; color: #c5a059; text-transform: uppercase;">{weekday_str}</span>
              <span style="display: block; font-size: 1.6rem; font-weight: 700; line-height: 1.1;">{day_str}</span>
              <span style="display: block; font-size: 0.8rem; color: #666;">{month_str} {year_str}</span>
            </div>
            <div>
              <span style="display: inline-block; {badge_style}">{badge}</span>
              <h3 style="margin: 0; font-size: 1.25rem;">{title}</h3>
              <p style="margin: 0.3rem 0 0; color: #666; font-size: 0.95rem;">
                ⏰ {start_t.replace(':', 'h')} - {end_t.replace(':', 'h')} &nbsp;|&nbsp; 📍 {location}
              </p>
            </div>
          </div>
          <button onclick="addSingleEvent('{title_escaped}', '{iso_start}', '{iso_end}', '{location_escaped}', '{desc_escaped}')" class="{btn_class}" style="font-size: 0.85rem; padding: 0.5rem 0.9rem;">
            {btn_label}
          </button>
        </div>"""

        return html_code

    def generate_html(self):
        code = self.build_event_html()
        self.preview_text.delete("1.0", tk.END)
        self.preview_text.insert(tk.END, code)

    def copy_to_clipboard(self):
        code = self.preview_text.get("1.0", tk.END).strip()
        if code:
            self.root.clipboard_clear()
            self.root.clipboard_append(code)
            messagebox.showinfo("Succès", "Le code HTML a été copié dans le presse-papiers !")

    def insert_into_file(self):
        code = self.build_event_html()
        if not code:
            return

        # Recherche du fichier programme.html
        default_file = "programme.html"
        if not os.path.exists(default_file):
            file_path = filedialog.askopenfilename(
                title="Sélectionner le fichier programme.html",
                filetypes=[("Fichiers HTML", "*.html")]
            )
        else:
            file_path = default_file

        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Insertion dans la zone <div class="agenda-list">
            target = '<div class="agenda-list" style="display: flex; flex-direction: column; gap: 1.2rem;">'
            if target in content:
                new_content = content.replace(target, target + "\n\n" + code)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                messagebox.showinfo("Succès", f"L'événement a été ajouté avec succès dans '{os.path.basename(file_path)}' !")
            else:
                messagebox.showwarning("Avertissement", f"La balise agenda-list n'a pas été trouvée dans '{file_path}'.")
        except Exception as e:
            messagebox.showerror("Erreur Fichier", f"Impossible de modifier le fichier : {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AgendaManagerApp(root)
    root.mainloop()