from __future__ import annotations

import tkinter
from tkinter import filedialog

import customtkinter
import tkintermapview
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin",
           "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}

# Approximate monthly climate averages for each national capital.
# Temperatures are in °C, precipitation in mm, and sunshine in hours.
CITIES = {
    "Dakar": {
        "country": "Senegal",
        "position": (14.7167, -17.4677),
        "temperature": [24, 24, 24, 24, 25, 27, 28, 28, 28, 28, 27, 25],
        "precipitation": [0, 0, 0, 0, 1, 16, 75, 210, 145, 45, 2, 0],
        "sunshine": [250, 250, 280, 280, 290, 240, 220, 190, 210, 250, 270, 260],
    },
    "Nouakchott": {
        "country": "Mauritania",
        "position": (18.0735, -15.9582),
        "temperature": [21, 22, 23, 24, 25, 27, 28, 29, 30, 30, 27, 23],
        "precipitation": [1, 1, 0, 0, 0, 1, 8, 31, 34, 8, 1, 1],
        "sunshine": [285, 275, 300, 300, 310, 285, 260, 240, 250, 290, 285, 280],
    },
    "Bamako": {
        "country": "Mali",
        "position": (12.6392, -8.0029),
        "temperature": [25, 28, 31, 32, 31, 28, 26, 25, 26, 28, 28, 25],
        "precipitation": [1, 1, 4, 20, 70, 135, 220, 290, 200, 60, 2, 1],
        "sunshine": [275, 260, 275, 260, 250, 210, 190, 190, 220, 270, 285, 280],
    },
    "Conakry": {
        "country": "Guinea",
        "position": (9.6412, -13.5784),
        "temperature": [26, 27, 27, 28, 28, 27, 26, 26, 26, 27, 27, 26],
        "precipitation": [1, 1, 2, 15, 110, 390, 1100, 1100, 650, 300, 65, 5],
        "sunshine": [210, 205, 215, 210, 190, 135, 100, 100, 130, 170, 200, 210],
    },
    "Bissau": {
        "country": "Guinea-Bissau",
        "position": (11.8817, -15.6178),
        "temperature": [26, 27, 28, 29, 29, 28, 27, 27, 27, 28, 28, 27],
        "precipitation": [1, 1, 0, 1, 20, 150, 450, 600, 450, 180, 15, 1],
        "sunshine": [260, 250, 270, 270, 250, 195, 160, 155, 175, 230, 260, 265],
    },
    "Banjul": {
        "country": "The Gambia",
        "position": (13.4549, -16.5790),
        "temperature": [24, 25, 25, 26, 27, 28, 28, 28, 28, 28, 27, 25],
        "precipitation": [0, 0, 0, 0, 2, 25, 150, 350, 260, 65, 2, 0],
        "sunshine": [260, 260, 290, 290, 290, 245, 220, 200, 220, 270, 280, 270],
    },
}

NOTES = {
    "Dakar": "Atlantic coast, with a long dry season and a short summer rainy season.",
    "Nouakchott": "Hot, arid coastal climate. Rainfall is scarce and mostly falls in late summer.",
    "Bamako": "Hot Sahelian climate, with most rain falling from June through September.",
    "Conakry": "Humid tropical coast; the heaviest rains arrive during July and August.",
    "Bissau": "Distinct wet and dry seasons, with very heavy summer rainfall.",
    "Banjul": "Coastal climate with a warm dry season and a pronounced summer rainy season.",
}

NOTES_FR = {
    "Dakar": "Côte atlantique, avec une longue saison sèche et une courte saison des pluies estivale.",
    "Nouakchott": "Climat côtier chaud et aride. Les pluies sont rares et tombent surtout à la fin de l'été.",
    "Bamako": "Climat sahélien chaud, avec la plupart des pluies entre juin et septembre.",
    "Conakry": "Côte tropicale humide ; les pluies les plus fortes arrivent en juillet et août.",
    "Bissau": "Saisons sèche et humide bien marquées, avec de très fortes pluies estivales.",
    "Banjul": "Climat côtier avec une saison sèche chaude et une saison des pluies estivale marquée.",
}

COUNTRIES_FR = {
    "Senegal": "Sénégal",
    "Mauritania": "Mauritanie",
    "Mali": "Mali",
    "Guinea": "Guinée",
    "Guinea-Bissau": "Guinée-Bissau",
    "The Gambia": "Gambie",
}

QUANTITY_LABELS = {
    "en": {
        "Temperature": "Temperature",
        "Precipitation": "Precipitation",
        "Sunshine": "Sunshine",
    },
    "fr": {
        "Temperature": "Température",
        "Precipitation": "Précipitations",
        "Sunshine": "Ensoleillement",
    },
}

APPEARANCE_LABELS = {
    "en": {"System": "System", "Light": "Light", "Dark": "Dark"},
    "fr": {"System": "Système", "Light": "Clair", "Dark": "Sombre"},
}

UI_TEXT = {
    "en": {
        "window_title": "West Africa Climate",
        "brand": "WEST AFRICA",
        "subtitle": "Climate explorer",
        "language": "Language",
        "appearance": "Appearance",
        "annual_mean": "Annual mean",
        "warmest_month": "Warmest month",
        "annual_rainfall": "Annual rainfall",
        "annual_sunshine": "Annual sunshine",
        "annual_average": "annual average",
        "estimated_yearly_total": "estimated yearly total",
        "search_placeholder": "Search for a place",
        "search": "Search",
        "zoom": "Zoom",
        "map_attribution": "Map tiles © OpenStreetMap contributors",
        "chart_title": "Monthly climate",
        "options_title": "Climate options",
        "chart": "Chart",
        "temperature_unit": "Temperature unit",
        "compare_with": "Compare with",
        "no_comparison": "None",
        "center_map": "Center map on selected city",
        "save_chart": "Save chart as PNG",
        "notes_title": "City notes",
        "notes_about": "Notes about {name}",
        "notes_persistence": "Notes are kept while this app is open.",
        "place_not_found": "Place not found",
        "temperature_axis": "Temperature ({unit})",
        "precipitation_axis": "Rainfall (mm)",
        "sunshine_axis": "Sunshine (hours)",
        "save_dialog_title": "Save climate chart",
        "png_image": "PNG image",
    },
    "fr": {
        "window_title": "Climat de l'Afrique de l'Ouest",
        "brand": "AFRIQUE DE L'OUEST",
        "subtitle": "Explorateur climatique",
        "language": "Langue",
        "appearance": "Apparence",
        "annual_mean": "Moyenne annuelle",
        "warmest_month": "Mois le plus chaud",
        "annual_rainfall": "Précipitations annuelles",
        "annual_sunshine": "Ensoleillement annuel",
        "annual_average": "moyenne mensuelle",
        "estimated_yearly_total": "total annuel estimé",
        "search_placeholder": "Rechercher un lieu",
        "search": "Rechercher",
        "zoom": "Zoom",
        "map_attribution": "Tuiles © contributeurs OpenStreetMap",
        "chart_title": "Climat mensuel",
        "options_title": "Options climatiques",
        "chart": "Graphique",
        "temperature_unit": "Unité de température",
        "compare_with": "Comparer avec",
        "no_comparison": "Aucune",
        "center_map": "Centrer la carte sur la ville sélectionnée",
        "save_chart": "Enregistrer le graphique en PNG",
        "notes_title": "Notes sur la ville",
        "notes_about": "Notes sur {name}",
        "notes_persistence": "Les notes sont conservées pendant l'utilisation de l'application.",
        "place_not_found": "Lieu introuvable",
        "temperature_axis": "Température ({unit})",
        "precipitation_axis": "Précipitations (mm)",
        "sunshine_axis": "Ensoleillement (heures)",
        "save_dialog_title": "Enregistrer le graphique climatique",
        "png_image": "Image PNG",
    },
}

ACCENT = ("#2563eb", "#60a5fa")
MUTED = ("#64748b", "#94a3b8")


class ClimateApp(customtkinter.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.language = "en"
        self.title(self._text("window_title"))
        self.geometry("1320x850")
        self.minsize(1000, 700)

        self.city: str | None = None
        self.notes: dict[str, str] = {}
        self.appearance_mode = "System"
        self.unit = tkinter.StringVar(value="°C")
        self.quantity = tkinter.StringVar(value="Temperature")
        self.follow_selection = tkinter.BooleanVar(value=True)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self._create_sidebar()
        self._create_dashboard()
        self.select_city("Dakar")

    def _text(self, key: str) -> str:
        return UI_TEXT[self.language][key]

    def _localized_notes(self, name: str) -> str:
        return (NOTES if self.language == "en" else NOTES_FR)[name]

    def _country_name(self, name: str) -> str:
        country = CITIES[name]["country"]
        return country if self.language == "en" else COUNTRIES_FR[country]

    def _create_sidebar(self) -> None:
        sidebar = customtkinter.CTkFrame(self, width=205, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_rowconfigure(2, weight=1)

        self.brand_label = customtkinter.CTkLabel(
            sidebar, text=self._text("brand"), font=customtkinter.CTkFont(size=20, weight="bold")
        )
        self.brand_label.grid(row=0, column=0, padx=20, pady=(24, 2), sticky="w")
        self.subtitle_label = customtkinter.CTkLabel(
            sidebar, text=self._text("subtitle"), text_color=MUTED
        )
        self.subtitle_label.grid(row=1, column=0, padx=20, sticky="w")

        city_list = customtkinter.CTkScrollableFrame(sidebar, fg_color="transparent")
        city_list.grid(row=2, column=0, padx=10, pady=18, sticky="nsew")
        city_list.grid_columnconfigure(0, weight=1)
        self.city_buttons: dict[str, customtkinter.CTkButton] = {}
        for row, name in enumerate(CITIES):
            button = customtkinter.CTkButton(
                city_list,
                text=f"{name}  ·  {self._country_name(name)}",
                anchor="w",
                height=38,
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray85", "gray25"),
                command=lambda city=name: self.select_city(city),
            )
            button.grid(row=row, column=0, padx=3, pady=3, sticky="ew")
            self.city_buttons[name] = button

        self.language_label = customtkinter.CTkLabel(
            sidebar, text=self._text("language")
        )
        self.language_label.grid(row=3, column=0, padx=20, pady=(8, 4), sticky="w")
        self.language_menu = customtkinter.CTkOptionMenu(
            sidebar,
            values=["English", "Français"],
            command=self.change_language,
        )
        self.language_menu.set("English")
        self.language_menu.grid(row=4, column=0, padx=20, pady=(0, 8), sticky="ew")
        self.appearance_label = customtkinter.CTkLabel(
            sidebar, text=self._text("appearance")
        )
        self.appearance_label.grid(row=5, column=0, padx=20, pady=(8, 4), sticky="w")
        self.appearance_menu = customtkinter.CTkOptionMenu(
            sidebar,
            values=list(APPEARANCE_LABELS[self.language].values()),
            command=self.change_appearance_mode,
        )
        self.appearance_menu.set(APPEARANCE_LABELS[self.language][self.appearance_mode])
        self.appearance_menu.grid(row=6, column=0, padx=20, pady=(0, 20), sticky="ew")

    def _create_dashboard(self) -> None:
        main = customtkinter.CTkFrame(self, fg_color="transparent")
        main.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        main.grid_columnconfigure(0, weight=3, uniform="content")
        main.grid_columnconfigure(1, weight=2, uniform="content")
        main.grid_rowconfigure(2, weight=3, uniform="panels")
        main.grid_rowconfigure(3, weight=2, uniform="panels")

        header = customtkinter.CTkFrame(main, fg_color="transparent")
        header.grid(row=0, column=0, columnspan=2, pady=(0, 16), sticky="ew")
        self.city_label = customtkinter.CTkLabel(
            header, font=customtkinter.CTkFont(size=28, weight="bold")
        )
        self.city_label.grid(row=0, column=0, sticky="w")
        self.country_label = customtkinter.CTkLabel(header, text_color=MUTED)
        self.country_label.grid(row=1, column=0, sticky="w")

        cards = customtkinter.CTkFrame(main, fg_color="transparent")
        cards.grid(row=1, column=0, columnspan=2, pady=(0, 16), sticky="ew")
        for column in range(4):
            cards.grid_columnconfigure(column, weight=1, uniform="summary")
        self.cards = {
            "mean": self._value_card(cards, "annual_mean", 0),
            "warmest": self._value_card(cards, "warmest_month", 1),
            "rain": self._value_card(cards, "annual_rainfall", 2),
            "sun": self._value_card(cards, "annual_sunshine", 3),
        }

        self._create_map_panel(main)
        self._create_chart_panel(main)
        self._create_options_panel(main)
        self._create_notes_panel(main)

    def _value_card(
        self, master: customtkinter.CTkFrame, title_key: str, column: int
    ) -> dict[str, customtkinter.CTkLabel]:
        frame = customtkinter.CTkFrame(master)
        frame.grid(row=0, column=column, padx=(0, 10) if column < 3 else 0, sticky="nsew")
        frame.grid_columnconfigure(0, weight=1)
        title = customtkinter.CTkLabel(frame, text=self._text(title_key), text_color=MUTED)
        title.grid(
            row=0, column=0, padx=12, pady=(10, 0), sticky="w"
        )
        value = customtkinter.CTkLabel(
            frame, font=customtkinter.CTkFont(size=19, weight="bold")
        )
        value.grid(row=1, column=0, padx=12, pady=(2, 0), sticky="w")
        detail = customtkinter.CTkLabel(frame, text_color=MUTED)
        detail.grid(row=2, column=0, padx=12, pady=(0, 9), sticky="w")
        return {"title": title, "value": value, "detail": detail}

    def _create_map_panel(self, master: customtkinter.CTkFrame) -> None:
        panel = customtkinter.CTkFrame(master)
        panel.grid(row=2, column=0, padx=(0, 14), pady=(0, 14), sticky="nsew")
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)

        controls = customtkinter.CTkFrame(panel, fg_color="transparent")
        controls.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        controls.grid_columnconfigure(0, weight=1)
        self.search_entry = customtkinter.CTkEntry(
            controls, placeholder_text=self._text("search_placeholder")
        )
        self.search_entry.grid(row=0, column=0, padx=(0, 8), sticky="ew")
        self.search_entry.bind("<Return>", lambda _event: self.search_place())
        self.search_button = customtkinter.CTkButton(
            controls, text=self._text("search"), width=82, command=self.search_place
        )
        self.search_button.grid(row=0, column=1)

        self.map = tkintermapview.TkinterMapView(panel, corner_radius=12)
        self.map.grid(row=1, column=0, padx=10, sticky="nsew")
        self.map.set_position(13.5, -13.2)
        self.map.set_zoom(5)
        self.markers = {}
        for name, city in CITIES.items():
            self.markers[name] = self.map.set_marker(
                *city["position"],
                data=name,
                command=lambda marker: self.select_city(marker.data),
            )

        footer = customtkinter.CTkFrame(panel, fg_color="transparent")
        footer.grid(row=2, column=0, padx=12, pady=(6, 8), sticky="ew")
        footer.grid_columnconfigure(1, weight=1)
        self.zoom_label = customtkinter.CTkLabel(footer, text=self._text("zoom"))
        self.zoom_label.grid(row=0, column=0, padx=(0, 8))
        self.zoom_slider = customtkinter.CTkSlider(
            footer,
            from_=4,
            to=12,
            number_of_steps=8,
            command=lambda zoom: self.map.set_zoom(round(zoom)),
        )
        self.zoom_slider.set(5)
        self.zoom_slider.grid(row=0, column=1, sticky="ew")
        self.map_attribution_label = customtkinter.CTkLabel(
            panel, text=self._text("map_attribution"), text_color=MUTED
        )
        self.map_attribution_label.grid(
            row=3, column=0, padx=12, pady=(0, 8), sticky="e"
        )

    def _create_chart_panel(self, master: customtkinter.CTkFrame) -> None:
        panel = customtkinter.CTkFrame(master)
        panel.grid(row=3, column=0, padx=(0, 14), sticky="nsew")
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)
        self.chart_title = customtkinter.CTkLabel(
            panel, text=self._text("chart_title"),
            font=customtkinter.CTkFont(weight="bold"),
        )
        self.chart_title.grid(row=0, column=0, padx=14, pady=(10, 0), sticky="w")
        self.figure = Figure(figsize=(6, 2.5), dpi=100, constrained_layout=True)
        self.chart = self.figure.add_subplot(111)
        self.chart_canvas = FigureCanvasTkAgg(self.figure, master=panel)
        self.chart_canvas.get_tk_widget().grid(
            row=1, column=0, padx=8, pady=(0, 8), sticky="nsew"
        )

    def _create_options_panel(self, master: customtkinter.CTkFrame) -> None:
        panel = customtkinter.CTkFrame(master)
        panel.grid(row=2, column=1, padx=(0, 0), pady=(0, 14), sticky="nsew")
        panel.grid_columnconfigure(0, weight=1)
        self.options_title = customtkinter.CTkLabel(
            panel, text=self._text("options_title"),
            font=customtkinter.CTkFont(weight="bold"),
        )
        self.options_title.grid(row=0, column=0, padx=16, pady=(14, 8), sticky="w")
        self.chart_label = customtkinter.CTkLabel(
            panel, text=self._text("chart"), text_color=MUTED
        )
        self.chart_label.grid(row=1, column=0, padx=16, sticky="w")
        self.quantity_menu = customtkinter.CTkOptionMenu(
            panel,
            values=list(QUANTITY_LABELS[self.language].values()),
            command=self.change_quantity,
        )
        self.quantity_menu.set(QUANTITY_LABELS[self.language][self.quantity.get()])
        self.quantity_menu.grid(row=2, column=0, padx=16, pady=(4, 12), sticky="ew")
        self.temperature_unit_label = customtkinter.CTkLabel(
            panel, text=self._text("temperature_unit"), text_color=MUTED
        )
        self.temperature_unit_label.grid(row=3, column=0, padx=16, sticky="w")
        unit_row = customtkinter.CTkFrame(panel, fg_color="transparent")
        unit_row.grid(row=4, column=0, padx=12, pady=(2, 12), sticky="w")
        for unit in ("°C", "°F"):
            customtkinter.CTkRadioButton(
                unit_row,
                text=unit,
                value=unit,
                variable=self.unit,
                command=self.update_city_view,
            ).pack(side="left", padx=5)
        self.compare_label = customtkinter.CTkLabel(
            panel, text=self._text("compare_with"), text_color=MUTED
        )
        self.compare_label.grid(row=5, column=0, padx=16, sticky="w")
        self.compare_box = customtkinter.CTkComboBox(
            panel,
            values=[self._text("no_comparison"), *CITIES],
            state="readonly",
            command=lambda _value: self.draw_chart(),
        )
        self.compare_box.set(self._text("no_comparison"))
        self.compare_box.grid(row=6, column=0, padx=16, pady=(4, 12), sticky="ew")
        self.follow_switch = customtkinter.CTkSwitch(
            panel,
            text=self._text("center_map"),
            variable=self.follow_selection,
        )
        self.follow_switch.grid(row=7, column=0, padx=16, pady=(2, 14), sticky="w")
        self.save_chart_button = customtkinter.CTkButton(
            panel,
            text=self._text("save_chart"),
            fg_color="transparent",
            border_width=1,
            command=self.save_chart,
        )
        self.save_chart_button.grid(row=8, column=0, padx=16, pady=(0, 14), sticky="ew")

    def _create_notes_panel(self, master: customtkinter.CTkFrame) -> None:
        panel = customtkinter.CTkFrame(master)
        panel.grid(row=3, column=1, sticky="nsew")
        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(1, weight=1)
        self.notes_label = customtkinter.CTkLabel(
            panel, text=self._text("notes_title"),
            font=customtkinter.CTkFont(weight="bold"),
        )
        self.notes_label.grid(row=0, column=0, padx=14, pady=(12, 6), sticky="w")
        self.notes_textbox = customtkinter.CTkTextbox(panel, wrap="word")
        self.notes_textbox.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.notes_persistence_label = customtkinter.CTkLabel(
            panel, text=self._text("notes_persistence"), text_color=MUTED
        )
        self.notes_persistence_label.grid(
            row=2, column=0, padx=12, pady=(0, 8), sticky="w"
        )

    def select_city(self, name: str) -> None:
        if self.city is not None:
            current_note = self.notes_textbox.get("1.0", "end-1c")
            if current_note != self._localized_notes(self.city):
                self.notes[self.city] = current_note
            else:
                self.notes.pop(self.city, None)
            self.city_buttons[self.city].configure(
                fg_color="transparent", text_color=("gray10", "gray90")
            )
            self.markers[self.city].set_text(None)

        self.city = name
        self.city_buttons[name].configure(fg_color=ACCENT, text_color=("white", "white"))
        self.markers[name].set_text(name)
        self.city_label.configure(text=name)
        self.country_label.configure(text=self._country_name(name))
        self.notes_label.configure(text=self._text("notes_about").format(name=name))
        self.notes_textbox.delete("1.0", "end")
        self.notes_textbox.insert(
            "1.0", self.notes.get(name, self._localized_notes(name))
        )
        if self.follow_selection.get():
            self.map.set_position(*CITIES[name]["position"])
        self.update_city_view()

    def temperatures(self, name: str) -> list[float]:
        values = CITIES[name]["temperature"]
        if self.unit.get() == "°F":
            return [value * 9 / 5 + 32 for value in values]
        return values

    def update_city_view(self) -> None:
        if self.city is None:
            return
        city = CITIES[self.city]
        temperatures = self.temperatures(self.city)
        warmest = max(range(12), key=temperatures.__getitem__)
        self.cards["mean"]["value"].configure(
            text=f"{sum(temperatures) / 12:.1f} {self.unit.get()}"
        )
        self.cards["mean"]["detail"].configure(text=self._text("annual_average"))
        self.cards["warmest"]["value"].configure(
            text=f"{temperatures[warmest]:.1f} {self.unit.get()}"
        )
        month = MONTHS[self.language][warmest]
        self.cards["warmest"]["detail"].configure(text=f"in {month}" if self.language == "en" else f"en {month}")
        self.cards["rain"]["value"].configure(
            text=f"{sum(city['precipitation']):,} mm"
        )
        self.cards["rain"]["detail"].configure(text=self._text("estimated_yearly_total"))
        self.cards["sun"]["value"].configure(text=f"{sum(city['sunshine']):,} h")
        self.cards["sun"]["detail"].configure(text=self._text("estimated_yearly_total"))
        self.draw_chart()

    def _mpl_color(self, color: str | tuple[str, str]) -> str:
        if isinstance(color, tuple):
            color = color[0] if customtkinter.get_appearance_mode() == "Light" else color[1]
        red, green, blue = (component // 257 for component in self.winfo_rgb(color))
        return f"#{red:02x}{green:02x}{blue:02x}"

    def draw_chart(self) -> None:
        if self.city is None:
            return
        quantity = self.quantity.get()
        values = (
            self.temperatures(self.city)
            if quantity == "Temperature"
            else CITIES[self.city]["precipitation" if quantity == "Precipitation" else "sunshine"]
        )
        accent = self._mpl_color(ACCENT)
        foreground = self._mpl_color(("gray20", "gray85"))
        background = self._mpl_color(("gray95", "gray14"))
        self.chart.clear()
        self.figure.set_facecolor(background)
        self.chart.set_facecolor(background)
        comparison = self.compare_box.get()
        has_comparison = comparison != self._text("no_comparison") and comparison != self.city

        if quantity == "Temperature":
            self.chart.plot(
                range(12), values, color=accent, linewidth=2.4, marker="o",
                markersize=4, label=self.city,
            )
            self.chart.fill_between(range(12), values, min(values) - 2, color=accent, alpha=0.12)
            ylabel = self._text("temperature_axis").format(unit=self.unit.get())
        else:
            current_positions = (
                [position - 0.18 for position in range(12)]
                if has_comparison else range(12)
            )
            self.chart.bar(
                current_positions, values, color=accent,
                width=0.32 if has_comparison else 0.62, label=self.city,
            )
            ylabel = self._text(
                "precipitation_axis" if quantity == "Precipitation" else "sunshine_axis"
            )

        if has_comparison:
            compare_values = (
                self.temperatures(comparison)
                if quantity == "Temperature"
                else CITIES[comparison]["precipitation" if quantity == "Precipitation" else "sunshine"]
            )
            if quantity == "Temperature":
                self.chart.plot(
                    range(12), compare_values, color="#f97316", linewidth=1.8,
                    linestyle="--", marker="o", markersize=3, label=comparison,
                )
            else:
                self.chart.bar(
                    [position + 0.18 for position in range(12)],
                    compare_values, width=0.32, color="#f97316",
                    alpha=0.8,
                    label=comparison,
                )
        self.chart.set_xticks(range(12), MONTHS[self.language])
        self.chart.set_ylabel(ylabel, color=foreground, fontsize=8)
        self.chart.tick_params(colors=foreground, labelsize=8)
        self.chart.grid(axis="y", alpha=0.2)
        for spine in self.chart.spines.values():
            spine.set_color(foreground)
        if has_comparison:
            self.chart.legend(frameon=False, fontsize=8, labelcolor=foreground)
        self.chart_canvas.draw_idle()

    def change_quantity(self, label: str) -> None:
        labels = QUANTITY_LABELS[self.language]
        self.quantity.set(next(quantity for quantity, translated in labels.items() if translated == label))
        self.draw_chart()

    def change_language(self, label: str) -> None:
        new_language = "fr" if label == "Français" else "en"
        if new_language == self.language:
            return

        old_language = self.language
        selected_comparison = self.compare_box.get()
        had_no_comparison = selected_comparison == UI_TEXT[old_language]["no_comparison"]
        if self.city is not None:
            current_note = self.notes_textbox.get("1.0", "end-1c")
            if current_note != self._localized_notes(self.city):
                self.notes[self.city] = current_note
            else:
                self.notes.pop(self.city, None)

        self.language = new_language
        self.title(self._text("window_title"))
        self.brand_label.configure(text=self._text("brand"))
        self.subtitle_label.configure(text=self._text("subtitle"))
        self.language_label.configure(text=self._text("language"))
        self.appearance_label.configure(text=self._text("appearance"))
        self.appearance_menu.configure(values=list(APPEARANCE_LABELS[new_language].values()))
        self.appearance_menu.set(APPEARANCE_LABELS[new_language][self.appearance_mode])

        for name, button in self.city_buttons.items():
            button.configure(text=f"{name}  ·  {self._country_name(name)}")
        for key in ("mean", "warmest", "rain", "sun"):
            title_key = {
                "mean": "annual_mean",
                "warmest": "warmest_month",
                "rain": "annual_rainfall",
                "sun": "annual_sunshine",
            }[key]
            self.cards[key]["title"].configure(text=self._text(title_key))

        self.search_entry.configure(placeholder_text=self._text("search_placeholder"))
        self.search_button.configure(text=self._text("search"))
        self.zoom_label.configure(text=self._text("zoom"))
        self.map_attribution_label.configure(text=self._text("map_attribution"))
        self.chart_title.configure(text=self._text("chart_title"))
        self.options_title.configure(text=self._text("options_title"))
        self.chart_label.configure(text=self._text("chart"))
        self.quantity_menu.configure(values=list(QUANTITY_LABELS[new_language].values()))
        self.quantity_menu.set(QUANTITY_LABELS[new_language][self.quantity.get()])
        self.temperature_unit_label.configure(text=self._text("temperature_unit"))
        self.compare_label.configure(text=self._text("compare_with"))
        self.compare_box.configure(
            values=[self._text("no_comparison"), *CITIES]
        )
        self.compare_box.set(
            self._text("no_comparison") if had_no_comparison else selected_comparison
        )
        self.follow_switch.configure(text=self._text("center_map"))
        self.save_chart_button.configure(text=self._text("save_chart"))
        self.notes_label.configure(
            text=self._text("notes_about").format(name=self.city or "")
        )
        self.notes_persistence_label.configure(text=self._text("notes_persistence"))
        if self.city is not None:
            self.notes_textbox.delete("1.0", "end")
            self.notes_textbox.insert(
                "1.0", self.notes.get(self.city, self._localized_notes(self.city))
            )
        self.update_city_view()

    def search_place(self) -> None:
        query = self.search_entry.get().strip()
        if not query:
            return
        found = self.map.set_address(query, marker=True)
        if not found:
            self.search_entry.configure(placeholder_text=self._text("place_not_found"))
        else:
            self.search_entry.delete(0, "end")

    def save_chart(self) -> None:
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[(self._text("png_image"), "*.png")],
            title=self._text("save_dialog_title"),
        )
        if path:
            self.figure.savefig(path, dpi=160, facecolor=self.figure.get_facecolor())

    def change_appearance_mode(self, mode: str) -> None:
        reverse_modes = {
            translated: canonical
            for canonical, translated in APPEARANCE_LABELS[self.language].items()
        }
        self.appearance_mode = reverse_modes[mode]
        customtkinter.set_appearance_mode(self.appearance_mode)
        self.draw_chart()


if __name__ == "__main__":
    customtkinter.set_appearance_mode("System")
    customtkinter.set_default_color_theme("blue")
    ClimateApp().mainloop()
