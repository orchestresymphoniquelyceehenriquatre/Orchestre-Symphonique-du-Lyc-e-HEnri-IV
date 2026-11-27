#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "programme_data.json"
HTML_FILE = "programme.html"

DEFAULT_DATA = {
    "season": "2026 - 2027",
    "pieces": [
        {
            "title": "Symphonie n° 5 en ut mineur",
            "composer": "Ludwig van Beethoven",
            "category": "Œuvre Principale",
            "description": "Célèbre pour son motif initial de quatre notes, la 5ᵉ Symphonie est une œuvre majeure du répertoire symphonique, symbolisant la lutte et le triomphe."
        },
        {
            "title": "Ouverture d'Egmont, Op. 84",
            "composer": "Ludwig van Beethoven",
            "category": "Ouverture",
            "description": "Musique de scène puissante écrite pour la pièce de Goethe, empreinte de passion héroïque et de ferveur dramatique."
        },
        {
            "title": "Danses Slaves, Op. 46",
            "composer": "Antonin Dvořák",
            "category": "Pièce Complémentaire",
            "description": "Une sélection de morceaux vifs et colorés inspirés du folklore bohémien, apportant fraîcheur et rythmes entraînants à notre programme."
        }
    ],
    "events": [
        {
            "type": "repetition",
            "title": "Répétition Générale de Rentrée",
            "date_start": "2026-10-04T10:00:00",
            "date_end": "2026-10-04T13:00:00",
            "location": "Lycée Henri IV (Salle de Musique)",
            "description": "Répétition de l'Orchestre Symphonique"
        },
        {
            "type": "repetition",
            "title": "Répétition Mensuelle - Beethoven",
            "date_start": "2026-11-15T10:00:00",
            "date_end": "2026-11-15T13:00:00",
            "location": "Lycée Henri IV",
            "description": "Travail de la 5ème Symphonie de Beethoven"
        },
        {
            "type": "concert",
            "title": "Concert d'Hiver de l'Orchestre",
            "date_start": "2026-12-18T20:00:00",
            "date_end": "2026-12-18T22:00:00",
            "location": "Chapelle du Lycée Henri IV, 23 rue Clovis 75005 Paris",
            "description": "Grand concert d'hiver de l'Orchestre Symphonique"
        },
        {
            "type": "concert",
            "title": "Grand Concert Symphonique de Printemps",
            "date_start": "2027-05-22T20:30:00",
            "date_end": "2027-05-22T22:30:00",
            "location": "Salle Paillette, Lycée Henri IV, 23 rue Clovis 75005 Paris",
            "description": "Grand concert symphonique annuel sous la direction de John Dawkins"
        }
    ]
}

MONTHS_FR = {
    1: "JAN", 2: "FÉV", 3: "MAR", 4: "AVR", 5: "MAI", 6: "JUIN",
    7: "JUIL", 8: "AOÛT", 9: "SEPT", 10: "OCT", 11: "NOV", 12: "DÉC"
}

DAYS_FR = {
    0: "LUN", 1: "MAR", 2: "MER", 3: "JEU", 4: "VEN", 5: "SAM", 6: "DIM"
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return DEFAULT_DATA

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def generate_html_file(data):
    pieces_html = ""
    for piece in data.get("pieces", []):
        pieces_html += f"""
        <div class="history-card" style="border-top: 4px solid #c5a059;">
          <span style="font-size: 0.85rem; font-weight: 600; letter-spacing: 1px; color: #c5a059; text-transform: uppercase;">{piece['category']}</span>
          <h3 class="card-title" style="margin-top: 0.5rem; font-size: 1.5rem;">{piece['title']}</h3>
          <p style="font-style: italic; color: #666; margin-bottom: 0.8rem;">{piece['composer']}</p>
          <p>{piece['description']}</p>
        </div>"""

    events_html = ""
    for ev in data.get("events", []):
        dt_start = datetime.fromisoformat(ev["date_start"])
        dt_end = datetime.fromisoformat(ev["date_end"])
        
        day_str = DAYS_FR[dt_start.weekday()]
        num_str = f"{dt_start.day:02d}"
        month_str = f"{MONTHS_FR[dt_start.month]} {dt_start.year}"
        
        time_str = f"{dt_start.strftime('%Hh%M')} - {dt_end.strftime('%Hh%M')}".replace("h00", "h")
        
        if ev["type"] == "concert":
            badge_html = '<span style="display: inline-block; background: #fef3c7; color: #92400e; font-size: 0.75rem; font-weight: 700; padding: 0.2rem 0.6rem; border-radius: 12px; margin-bottom: 0.4rem;">🎺 Concert</span>'
            box_style = 'border-left: 5px solid #c5a059;'
            date_bg = 'background: #fdf8ed; border: 1px solid #c5a059;'
            btn_class = 'btn-primary'
        else:
            badge_html = '<span style="display: inline-block; background: #eef2ff; color: #3730a3; font-size: 0.75rem; font-weight: 600; padding: 0.2rem 0.6rem; border-radius: 12px; margin-bottom: 0.4rem;">Répétition</span>'
            box_style = ''
            date_bg = 'background: #f4f0eb;'
            btn_class = 'btn-outline'

        events_html += f"""
        <div class="agenda-item {ev['type']}" data-type="{ev['type']}" data-date="{ev['date_start']}" style="background: #fff; border-radius: 8px; padding: 1.2rem 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.06); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; {box_style}">
          <div style="display: flex; align-items: center; gap: 1.5rem;">
            <div style="{date_bg} padding: 0.8rem 1.2rem; border-radius: 6px; text-align: center; min-width: 90px;">
              <span style="display: block; font-size: 0.8rem; font-weight: 700; color: #c5a059; text-transform: uppercase;">{day_str}</span>
              <span style="display: block; font-size: 1.6rem; font-weight: 700; line-height: 1.1;">{num_str}</span>
              <span style="display: block; font-size: 0.8rem; color: #666;">{month_str}</span>
            </div>
            <div>
              {badge_html}
              <h3 style="margin: 0; font-size: 1.2rem;">{ev['title']}</h3>
              <p style="margin: 0.3rem 0 0; color: #666; font-size: 0.95rem;">
                ⏰ {time_str} &nbsp;|&nbsp; 📍 {ev['location']}
              </p>
            </div>
          </div>
          <button onclick="addSingleEvent('{ev['title']}', '{ev['date_start']}', '{ev['date_end']}', '{ev['location']}', '{ev['description']}')" class="btn {btn_class}" style="font-size: 0.85rem; padding: 0.5rem 0.9rem;">
            📅 Ajouter
          </button>
        </div>"""

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Programme & Agenda - Orchestre Symphonique du Lycée Henri IV</title>
  <meta name="description" content="Découvrez le programme musical et l'agenda des répétitions et concerts de l'Orchestre Symphonique du Lycée Henri IV à Paris.">
  <link rel="shortcut icon" href="assets/logo.ico" type="image/x-icon">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
  <style>
    .hero-section.hero-small {{
      min-height: auto !important;
      padding: 5rem 0 2rem 0 !important;
    }}
    .hero-small .hero-content {{
      padding-top: 1rem !important;
      padding-bottom: 1rem !important;
    }}
    .hero-small .hero-title {{
      font-size: 2.2rem !important;
      margin-bottom: 0.5rem !important;
    }}
    .hero-small .hero-description {{
      font-size: 1rem !important;
      margin-bottom: 0 !important;
      max-width: 600px;
    }}
    .past-event {{
      display: none !important;
    }}
  </style>
</head>
<body>

  <header class="main-header" id="header">
    <div class="container header-container">
      <a href="index.html" class="brand-logo" aria-label="Accueil Orchestre Henri IV">
        <img src="assets/logo-h4so.svg" alt="Emblème de l'Orchestre Symphonique du Lycée Henri IV" width="52" height="52">
        <div class="brand-text">
          <span class="brand-title">Orchestre Symphonique</span>
          <span class="brand-sub">Lycée Henri IV</span>
        </div>
      </a>
      <button class="menu-toggle" id="menuToggle" aria-label="Menu de navigation" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
      <nav class="main-nav" id="mainNav">
        <ul>
          <li><a href="index.html">L'Orchestre</a></li>
          <li><a href="programme.html" class="active">Programme & Agenda</a></li>
          <li><a href="index.html#contact">Contact & Accès</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <section class="hero-section hero-small">
    <div class="hero-bg">
      <img src="assets/hero.jpg" alt="Orchestre Symphonique du Lycée Henri IV">
      <div class="hero-overlay"></div>
    </div>
    <div class="container hero-content">
      <span class="section-subtitle">Saison {data.get('season', '2026 - 2027')}</span>
      <h1 class="hero-title">Programme & Agenda</h1>
      <p class="hero-description">
        Les œuvres au programme et le calendrier de nos répétitions et concerts à venir.
      </p>
    </div>
  </section>

  <section id="programme-musical" class="section" style="padding-top: 2.5rem;">
    <div class="container">
      <div class="section-header">
        <span class="section-subtitle">Répertoire</span>
        <h2 class="section-title">Les Œuvres au Programme</h2>
        <div class="gold-divider"></div>
      </div>
      <div class="programme-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; margin-top: 2rem;">
        {pieces_html}
      </div>
    </div>
  </section>

  <section id="agenda" class="section section-parchment">
    <div class="container">
      <div class="section-header">
        <span class="section-subtitle">Calendrier</span>
        <h2 class="section-title">Agenda à venir</h2>
        <div class="gold-divider"></div>
      </div>
      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 2rem;">
        <div class="agenda-filters" style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
          <button class="btn btn-outline filter-btn active" data-filter="all">Tous les événements à venir</button>
          <button class="btn btn-outline filter-btn" data-filter="concert">Concerts 🎺</button>
          <button class="btn btn-outline filter-btn" data-filter="repetition">Répétitions 🎻</button>
        </div>
        <button onclick="downloadFullCalendar()" class="btn btn-primary">
          📥 Exporter l'agenda à venir (.ics)
        </button>
      </div>
      <div id="no-events-msg" style="display: none; text-align: center; padding: 2rem; color: #666; font-style: italic;">
        Aucun événement à venir pour le moment dans cette catégorie.
      </div>
      <div class="agenda-list" style="display: flex; flex-direction: column; gap: 1.2rem;">
        {events_html}
      </div>
    </div>
  </section>

  <footer id="contact" class="main-footer">
    <div class="container footer-container">
      <div class="footer-col brand-col">
        <div class="footer-brand">
          <img src="assets/logo-h4so.svg" alt="Logo Henri IV" width="48" height="48">
          <div>
            <h4>Orchestre Symphonique</h4>
            <p>Lycée Henri IV</p>
          </div>
        </div>
      </div>
      <div class="footer-col">
        <h5>Adresse & Accès</h5>
        <address>
          Lycée Henri IV<br>
          23, rue Clovis · 75005 Paris<br>
          <strong>Transports :</strong> Métro Cardinal Lemoine (Ligne 10) · RER B Luxembourg
        </address>
      </div>
      <div class="footer-col">
        <h5>Navigation</h5>
        <ul class="footer-links">
          <li><a href="index.html">L'Orchestre</a></li>
          <li><a href="programme.html">Programme & Agenda</a></li>
          <li><a href="https://www.instagram.com/orchestresymphoniquehenri4/" target="_blank" rel="noopener">Instagram ↗</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="container">
        <p>&copy; Orchestre Symphonique du Lycée Henri IV</p>
      </div>
    </div>
  </footer>

  <script>
    const menuToggle = document.getElementById('menuToggle');
    const mainNav = document.getElementById('mainNav');
    menuToggle.addEventListener('click', () => {{
      const expanded = menuToggle.getAttribute('aria-expanded') === 'true' || false;
      menuToggle.setAttribute('aria-expanded', !expanded);
      mainNav.classList.toggle('active');
    }});

    const agendaItems = document.querySelectorAll('.agenda-item');
    const noEventsMsg = document.getElementById('no-events-msg');

    function purgePastEvents() {{
      const now = new Date();
      agendaItems.forEach(item => {{
        const eventDateStr = item.getAttribute('data-date');
        if (eventDateStr) {{
          const eventDate = new Date(eventDateStr);
          if (eventDate < now) {{
            item.classList.add('past-event');
          }}
        }}
      }});
    }}

    const filterButtons = document.querySelectorAll('.filter-btn');
    function updateVisibility() {{
      const activeFilterBtn = document.querySelector('.filter-btn.active');
      const filter = activeFilterBtn ? activeFilterBtn.getAttribute('data-filter') : 'all';
      let visibleCount = 0;

      agendaItems.forEach(item => {{
        const isPast = item.classList.contains('past-event');
        const itemType = item.getAttribute('data-type');
        if (!isPast && (filter === 'all' || itemType === filter)) {{
          item.style.display = 'flex';
          visibleCount++;
        }} else {{
          item.style.display = 'none';
        }}
      }});
      noEventsMsg.style.display = (visibleCount === 0) ? 'block' : 'none';
    }}

    filterButtons.forEach(btn => {{
      btn.addEventListener('click', () => {{
        filterButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        updateVisibility();
      }});
    }});

    purgePastEvents();
    updateVisibility();

    function formatICSDate(dateStr) {{
      const date = new Date(dateStr);
      return date.toISOString().replace(/-|:|\.\d+/g, '');
    }}

    function addSingleEvent(title, startISO, endISO, location, description) {{
      const startFormatted = formatICSDate(startISO);
      const endFormatted = formatICSDate(endISO);
      const icsData = `BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Orchestre Symphonique Lycée Henri IV//FR
BEGIN:VEVENT
SUMMARY:${{title}}
DESCRIPTION:${{description}}
LOCATION:${{location}}
DTSTART:${{startFormatted}}
DTEND:${{endFormatted}}
END:VEVENT
END:VCALENDAR`;
      const blob = new Blob([icsData], {{ type: 'text/calendar;charset=utf-8' }});
      const link = document.createElement('a');
      link.href = window.URL.createObjectURL(blob);
      link.download = `${{title.replace(/[^a-zA-Z0-9]/g, '_')}}.ics`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }}

    function downloadFullCalendar() {{
      let eventsICS = '';
      agendaItems.forEach(item => {{
        if (!item.classList.contains('past-event')) {{
          const title = item.querySelector('h3').innerText;
          const dateISO = item.getAttribute('data-date');
          const startFormatted = formatICSDate(dateISO);
          const endDate = new Date(new Date(dateISO).getTime() + 2 * 60 * 60 * 1000);
          const endFormatted = formatICSDate(endDate.toISOString());
          eventsICS += `BEGIN:VEVENT\nSUMMARY:${{title}}\nDTSTART:${{startFormatted}}\nDTEND:${{endFormatted}}\nLOCATION:Lycée Henri IV, 23 rue Clovis 75005 Paris\nEND:VEVENT\n`;
        }}
      }});

      if (!eventsICS) {{
        alert("Aucun événement à venir à exporter.");
        return;
      }}

      const fullIcsData = `BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Orchestre Symphonique Lycée Henri IV//FR
${{eventsICS}}END:VCALENDAR`;

      const blob = new Blob([fullIcsData], {{ type: 'text/calendar;charset=utf-8' }});
      const link = document.createElement('a');
      link.href = window.URL.createObjectURL(blob);
      link.download = `Saison_Orchestre_Henri_IV.ics`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }}
  </script>
</body>
</html>"""

    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(full_html)

# ==================== INTERFACE GRAPHIQUE (TKINTER) ====================

class ProgrammeManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Orchestre Symphonique Henri IV - Gestionnaire de Programme")
        self.geometry("1000x700")
        self.minsize(850, 600)

        self.data = load_data()

        # Styles TTK
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()

        # En-tête supérieur
        self.create_header()

        # Onglets
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

        # Création des onglets
        self.tab_pieces = ttk.Frame(self.notebook)
        self.tab_events = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_pieces, text=" 🎼 Œuvres Musicales ")
        self.notebook.add(self.tab_events, text=" 📅 Agenda & Événements ")

        # Construction du contenu des onglets
        self.build_pieces_tab()
        self.build_events_tab()

        # Barre de statut inférieure
        self.create_footer()

        # Remplissage initial
        self.refresh_pieces_tree()
        self.refresh_events_tree()

    def configure_styles(self):
        gold_color = "#c5a059"
        dark_blue = "#1e293b"
        
        self.style.configure("TFrame", background="#f8fafc")
        self.style.configure("Header.TFrame", background=dark_blue)
        self.style.configure("Header.TLabel", background=dark_blue, foreground="#ffffff", font=("Inter", 14, "bold"))
        self.style.configure("SubHeader.TLabel", background=dark_blue, foreground="#cbd5e1", font=("Inter", 9))
        
        self.style.configure("Treeview.Heading", font=("Inter", 10, "bold"), background="#e2e8f0")
        self.style.configure("Treeview", font=("Inter", 10), rowheight=28)
        
        self.style.configure("Accent.TButton", font=("Inter", 10, "bold"), background=gold_color, foreground="white")
        self.style.map("Accent.TButton", background=[("active", "#b08c48")])

    def create_header(self):
        header_frame = ttk.Frame(self, style="Header.TFrame", padding=15)
        header_frame.pack(fill=tk.X)

        title_box = ttk.Frame(header_frame, style="Header.TFrame")
        title_box.pack(side=tk.LEFT)

        ttk.Label(title_box, text="Orchestre Symphonique du Lycée Henri IV", style="Header.TLabel").pack(anchor=tk.W)
        ttk.Label(title_box, text="Panneau de Gestion du Répertoire et de l'Agenda", style="SubHeader.TLabel").pack(anchor=tk.W)

        # Saison & Bouton de Génération
        right_box = ttk.Frame(header_frame, style="Header.TFrame")
        right_box.pack(side=tk.RIGHT)

        ttk.Label(right_box, text="Saison :", style="SubHeader.TLabel").pack(side=tk.LEFT, padx=5)
        self.season_var = tk.StringVar(value=self.data.get("season", "2026 - 2027"))
        season_entry = ttk.Entry(right_box, textvariable=self.season_var, width=12)
        season_entry.pack(side=tk.LEFT, padx=5)

        gen_btn = ttk.Button(right_box, text="⚡ Enregistrer & Générer HTML", style="Accent.TButton", command=self.save_and_generate)
        gen_btn.pack(side=tk.LEFT, padx=10)

    def create_footer(self):
        self.status_var = tk.StringVar(value="Prêt")
        status_bar = ttk.Label(self, textvariable=self.status_var, font=("Inter", 9), relief=tk.SUNKEN, anchor=tk.W, padding=5)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)

    # ------------------ ONGLET PIÈCES ------------------
    def build_pieces_tab(self):
        # Panneau divisé : Gauche (Liste), Droite (Formulaire)
        paned = ttk.PanedWindow(self.tab_pieces, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Frame Gauche
        left_frame = ttk.Frame(paned, padding=5)
        paned.add(left_frame, weight=3)

        # Treeview Morceaux
        columns = ("category", "title", "composer")
        self.pieces_tree = ttk.Treeview(left_frame, columns=columns, show="headings", selectmode="browse")
        self.pieces_tree.heading("category", text="Catégorie")
        self.pieces_tree.heading("title", text="Titre de l'œuvre")
        self.pieces_tree.heading("composer", text="Compositeur")
        
        self.pieces_tree.column("category", width=140)
        self.pieces_tree.column("title", width=220)
        self.pieces_tree.column("composer", width=180)

        scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.pieces_tree.yview)
        self.pieces_tree.configure(yscroll=scrollbar.set)

        self.pieces_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.pieces_tree.bind("<<TreeviewSelect>>", self.on_piece_select)

        # Frame Droite (Formulaire)
        right_frame = ttk.LabelFrame(paned, text=" Éditer un morceau ", padding=15)
        paned.add(right_frame, weight=2)

        ttk.Label(right_frame, text="Catégorie :").pack(anchor=tk.W, pady=(0, 2))
        self.piece_cat_var = tk.StringVar()
        ttk.Entry(right_frame, textvariable=self.piece_cat_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Titre de l'œuvre * :").pack(anchor=tk.W, pady=(0, 2))
        self.piece_title_var = tk.StringVar()
        ttk.Entry(right_frame, textvariable=self.piece_title_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Compositeur * :").pack(anchor=tk.W, pady=(0, 2))
        self.piece_composer_var = tk.StringVar()
        ttk.Entry(right_frame, textvariable=self.piece_composer_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Description :").pack(anchor=tk.W, pady=(0, 2))
        self.piece_desc_text = tk.Text(right_frame, height=5, font=("Inter", 9))
        self.piece_desc_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Boutons d'action
        btn_box = ttk.Frame(right_frame)
        btn_box.pack(fill=tk.X)

        ttk.Button(btn_box, text="+ Ajouter", command=self.add_piece_action).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        ttk.Button(btn_box, text="💾 Modifier", command=self.update_piece_action).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        ttk.Button(btn_box, text="🗑 Supprimer", command=self.delete_piece_action).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

    def refresh_pieces_tree(self):
        for item in self.pieces_tree.get_children():
            self.pieces_tree.delete(item)

        for idx, piece in enumerate(self.data.get("pieces", [])):
            self.pieces_tree.insert("", tk.END, iid=str(idx), values=(piece.get("category", ""), piece.get("title", ""), piece.get("composer", "")))

    def on_piece_select(self, event):
        selected = self.pieces_tree.selection()
        if not selected:
            return
        idx = int(selected[0])
        piece = self.data["pieces"][idx]

        self.piece_cat_var.set(piece.get("category", ""))
        self.piece_title_var.set(piece.get("title", ""))
        self.piece_composer_var.set(piece.get("composer", ""))
        self.piece_desc_text.delete("1.0", tk.END)
        self.piece_desc_text.insert(tk.END, piece.get("description", ""))

    def add_piece_action(self):
        title = self.piece_title_var.get().strip()
        composer = self.piece_composer_var.get().strip()
        category = self.piece_cat_var.get().strip() or "Œuvre"
        description = self.piece_desc_text.get("1.0", tk.END).strip()

        if not title or not composer:
            messagebox.showwarning("Champs requis", "Le titre et le compositeur sont obligatoires.")
            return

        self.data.setdefault("pieces", []).append({
            "title": title,
            "composer": composer,
            "category": category,
            "description": description
        })
        self.refresh_pieces_tree()
        self.status_var.set(f"Morceau '{title}' ajouté avec succès.")

    def update_piece_action(self):
        selected = self.pieces_tree.selection()
        if not selected:
            messagebox.showinfo("Sélection requise", "Veuillez sélectionner un morceau dans la liste.")
            return

        idx = int(selected[0])
        title = self.piece_title_var.get().strip()
        composer = self.piece_composer_var.get().strip()
        category = self.piece_cat_var.get().strip()
        description = self.piece_desc_text.get("1.0", tk.END).strip()

        if not title or not composer:
            messagebox.showwarning("Champs requis", "Le titre et le compositeur sont obligatoires.")
            return

        self.data["pieces"][idx] = {
            "title": title,
            "composer": composer,
            "category": category,
            "description": description
        }
        self.refresh_pieces_tree()
        self.status_var.set(f"Morceau '{title}' mis à jour.")

    def delete_piece_action(self):
        selected = self.pieces_tree.selection()
        if not selected:
            messagebox.showinfo("Sélection requise", "Veuillez sélectionner un morceau à supprimer.")
            return

        idx = int(selected[0])
        piece_title = self.data["pieces"][idx].get("title", "")
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer '{piece_title}' ?"):
            del self.data["pieces"][idx]
            self.refresh_pieces_tree()
            self.status_var.set(f"Morceau '{piece_title}' supprimé.")

    # ------------------ ONGLET ÉVÉNEMENTS ------------------
    def build_events_tab(self):
        paned = ttk.PanedWindow(self.tab_events, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Frame Gauche
        left_frame = ttk.Frame(paned, padding=5)
        paned.add(left_frame, weight=3)

        columns = ("type", "title", "start", "location")
        self.events_tree = ttk.Treeview(left_frame, columns=columns, show="headings", selectmode="browse")
        self.events_tree.heading("type", text="Type")
        self.events_tree.heading("title", text="Événement")
        self.events_tree.heading("start", text="Date & Heure")
        self.events_tree.heading("location", text="Lieu")

        self.events_tree.column("type", width=100)
        self.events_tree.column("title", width=220)
        self.events_tree.column("start", width=150)
        self.events_tree.column("location", width=180)

        scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.events_tree.yview)
        self.events_tree.configure(yscroll=scrollbar.set)

        self.events_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.events_tree.bind("<<TreeviewSelect>>", self.on_event_select)

        # Frame Droite (Formulaire Événement)
        right_frame = ttk.LabelFrame(paned, text=" Ajouter / Éditer un événement ", padding=15)
        paned.add(right_frame, weight=2)

        ttk.Label(right_frame, text="Type d'événement :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_type_var = tk.StringVar(value="repetition")
        type_cb = ttk.Combobox(right_frame, textvariable=self.ev_type_var, values=["repetition", "concert"], state="readonly")
        type_cb.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Titre :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_title_var = tk.StringVar()
        ttk.Entry(right_frame, textvariable=self.ev_title_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Date & Début (YYYY-MM-DD HH:MM) :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_start_var = tk.StringVar(value="2026-10-25 10:00")
        ttk.Entry(right_frame, textvariable=self.ev_start_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Heure de Fin (HH:MM) :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_end_var = tk.StringVar(value="13:00")
        ttk.Entry(right_frame, textvariable=self.ev_end_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Lieu :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_location_var = tk.StringVar(value="Lycée Henri IV, Paris")
        ttk.Entry(right_frame, textvariable=self.ev_location_var).pack(fill=tk.X, pady=(0, 10))

        ttk.Label(right_frame, text="Description :").pack(anchor=tk.W, pady=(0, 2))
        self.ev_desc_text = tk.Text(right_frame, height=3, font=("Inter", 9))
        self.ev_desc_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Boutons
        btn_box = ttk.Frame(right_frame)
        btn_box.pack(fill=tk.X)

        ttk.Button(btn_box, text="+ Ajouter", command=self.add_event_action).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        ttk.Button(btn_box, text="🗑 Supprimer", command=self.delete_event_action).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

    def refresh_events_tree(self):
        for item in self.events_tree.get_children():
            self.events_tree.delete(item)

        for idx, ev in enumerate(self.data.get("events", [])):
            dt = datetime.fromisoformat(ev["date_start"]).strftime("%d/%m/%Y %H:%M")
            ev_type = "🎺 Concert" if ev.get("type") == "concert" else "🎻 Répétition"
            self.events_tree.insert("", tk.END, iid=str(idx), values=(ev_type, ev.get("title", ""), dt, ev.get("location", "")))

    def on_event_select(self, event):
        selected = self.events_tree.selection()
        if not selected:
            return
        idx = int(selected[0])
        ev = self.data["events"][idx]

        self.ev_type_var.set(ev.get("type", "repetition"))
        self.ev_title_var.set(ev.get("title", ""))
        
        dt_start = datetime.fromisoformat(ev["date_start"])
        dt_end = datetime.fromisoformat(ev["date_end"])

        self.ev_start_var.set(dt_start.strftime("%Y-%m-%d %H:%M"))
        self.ev_end_var.set(dt_end.strftime("%H:%M"))
        self.ev_location_var.set(ev.get("location", ""))
        self.ev_desc_text.delete("1.0", tk.END)
        self.ev_desc_text.insert(tk.END, ev.get("description", ""))

    def add_event_action(self):
        ev_type = self.ev_type_var.get()
        title = self.ev_title_var.get().strip()
        start_str = self.ev_start_var.get().strip()
        end_str = self.ev_end_var.get().strip()
        location = self.ev_location_var.get().strip()
        description = self.ev_desc_text.get("1.0", tk.END).strip()

        if not title or not start_str or not end_str:
            messagebox.showwarning("Champs requis", "Le titre et la date/heure sont obligatoires.")
            return

        try:
            dt_start = datetime.strptime(start_str, "%Y-%m-%d %H:%M")
            dt_end = datetime.strptime(f"{start_str[:10]} {end_str}", "%Y-%m-%d %H:%M")

            self.data.setdefault("events", []).append({
                "type": ev_type,
                "title": title,
                "date_start": dt_start.isoformat(),
                "date_end": dt_end.isoformat(),
                "location": location or "Lycée Henri IV, Paris",
                "description": description
            })
            self.refresh_events_tree()
            self.status_var.set(f"Événement '{title}' ajouté.")
        except ValueError:
            messagebox.showerror("Format invalide", "Utilisez le format YYYY-MM-DD HH:MM (ex: 2026-10-25 10:00).")

    def delete_event_action(self):
        selected = self.events_tree.selection()
        if not selected:
            messagebox.showinfo("Sélection requise", "Veuillez sélectionner un événement à supprimer.")
            return

        idx = int(selected[0])
        ev_title = self.data["events"][idx].get("title", "")
        if messagebox.askyesno("Confirmation", f"Supprimer l'événement '{ev_title}' ?"):
            del self.data["events"][idx]
            self.refresh_events_tree()
            self.status_var.set(f"Événement '{ev_title}' supprimé.")

    def save_and_generate(self):
        # Mettre à jour la saison
        self.data["season"] = self.season_var.get().strip() or "2026 - 2027"

        # Sauvegarde JSON et Génération HTML
        save_data(self.data)
        generate_html_file(self.data)

        self.status_var.set("Fichiers programme_data.json et programme.html mis à jour !")
        messagebox.showinfo("Succès", "Données sauvegardées et fichier 'programme.html' généré avec succès !")

if __name__ == "__main__":
    app = ProgrammeManagerApp()
    app.mainloop()