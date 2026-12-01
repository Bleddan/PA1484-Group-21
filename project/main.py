import json
import sys
import time
import lvgl as lv
import network

## Används för att göra HTTP anrop till Trafiklabs API
import urequests

from board_lvgl import start_board
from debug_log import log
from secrets import WIFI_SSID, WIFI_PASSWORD, API_key

#US1.2B / US3.2B
#Här ska våra STATIONER med deras id som vi fick från API:et + de olika transport typerna
STATIONS = (
("Karlskrona Centralstation", "740000230"),
("Af Chapmangymnasiet", "740031814"),
("Afvelsgärdevägen", "740031811"),
("Alamedan", "740031817"),
("Ankaret", "740031823"),
("Annebo", "740031796"),
("AWA vägen", "740031813"),
("Backabo", "740031791"),
("Bastasjö", "740031801"),
("Benabacken", "740032098"),
("Berget", "740032009"),
("Bergåsa centrum", "740031781"),
("Bergåsa station", "740001537"),
("Bokskogsvägen", "740032096"),
("Bubbetorp", "740032010"),
("Carlandravägen", "740031812"),
("Carlemansvägen", "740031793"),
("Chapmansplan", "740031853"),
("Dalamad", "740032104"),
("Drottninggatan", "740031815"),
("Duverum", "740031894"),
("Egilslunden", "740031881"),
("Ekeberg", "740031789"),
("Ekedalsvägen Jämjö", "740031895"),
("Ekedalsvägen Lyckeby", "740031834"),
("Ekholmen", "740031874"),
("Färmanstorpsv", "740032107"),
("G Torhamns väg", "740031810"),
("Ga Riksvägen", "740031835"),
("Galgamarkstrappan", "740031888"),
("Granitvägen", "740032100"),
("Grönadal", "740032105"),
("Gullaberg", "740031828"),
("Gullberna", "740072447"),
("Gullberna station", "740031863"),
("H Martinsons väg", "740031809"),
("Hasslö", "740023345"),
("Herrgårdsvägen", "740031848"),
("Hultvägen", "740031868"),
("Hälsovägen", "740031832"),
("Hässlegårdens förskola", "740031803"),
("Hästö", "740031849"),
("Hästö idrottsplats", "740031847"),
("Intagsvägen", "740031790"),
("Järavägen", "740032169"),
("Jämjö centrum", "740000333"),
("Jämjö Parkvägen", "740010723"),
("Karlsgärde", "740032092"),
("Karlskrona Amiralen", "740031800"),
("Karlskrona Amiralitetstorget", "740040917"),
("Karlskrona Angöringen", "740031886"),
("Karlskrona campus Gräsvik", "740032188"),
("Karlskrona centrum", "740023372"),
("Karlskrona Handelshamnen", "740020699"),
("Karlskrona Kungsplan", "740020510"),
("Karlskrona Mariedal Motellet", "740024915"),
("Klakebäcksvägen", "740031896"),
("Knösö", "740031869"),
("Kronotorp", "740031794"),
("Kungsmarken A-huset", "740031826"),
("Kungsmarken B-huset", "740031825"),
("Kungsmarken centrum", "740031827"),
("Kvarngatan", "740031887"),
("Kyrkogården", "740031831"),
("Lagmansgatan", "740031880"),
("Lallerstedts gata", "740031865"),
("Landsvägsgatan", "740031777"),
("Lindesnäs", "740031783"),
("Lokstallarna", "740037242"),
("Lyckeby centrum", "740000663"),
("Lyckeby Slottsbacken", "740032193"),
("Långö", "740031879"),
("Lösen", "740031889"),
("Marieberg", "740031829"),
("Mjövikstrandsv", "740011061"),
("Mörtövägen", "740032018"),
("NKT Arena Karlskrona", "740032192"),
("NKT Verkö", "740031844"),
("Norra Hässlegården", "740031802"),
("Nättraby centrum", "740024966"),
("Nättraby Dalby", "740011165"),
("Nättraby hörnet", "740000564"),
("Nättraby kyrka", "740025541"),
("Nättraby skola", "740011166"),
("Nättrabyån", "740032115"),
("Ordensgatan", "740031882"),
("Polhemsgatan", "740031779"),
("Ramdala", "740011210"),
("Ringö", "740031837"),
("Ringöbron", "740031864"),
("Rosenhill", "740031892"),
("Rosenholm", "740032108"),
("Roslundavägen", "740032099"),
("Roxtec Verkö", "740031842"),
("Rödeby centrum", "740000521"),
("Rödeby Ek", "740011293"),
("Rödebyholm", "740023537"),
("Rödebyskolan", "740032013"),
("Saltö", "740031870"),
("Saltö torg", "740031871"),
("Silleboda", "740032087"),
("Silvervägen", "740031806"),
("Sjukhuset huvudentrén", "740024365"),
("Skillingenäs", "740032106"),
("Skärfva by", "740032074"),
("Skärva", "740032149"),
("Skönstavik", "740032091"),
("Spandelstorp", "740031808"),
("Spandelstorpskolan", "740031807"),
("Sparre", "740031816"),
("Stadsträdgården", "740031792"),
("Stationsvägen", "740032017"),
("Stationsvägen Slottsbacken", "740031799"),
("Strandgatan", "740031878"),
("Sturkövägen vägskäl E22", "740022583"),
("Sunnadal", "740031784"),
("Såglyckan", "740032095"),
("Södra Hässlegården", "740031805"),
("Södra Ringö", "740031838"),
("Toras väg", "740031841"),
("Torskors", "740011646"),
("Trastvägen", "740032016"),
("Trummenäs brygga", "740076466"),
("Tullparken", "740031877"),
("Tullskolan", "740031778"),
("Uranvägen Torskors", "740031859"),
("Vallby", "740031893"),
("Varvet", "740031821"),
("Verkö", "740031840"),
("Verkö färjeterminalen", "740022976"),
("Wämöparken", "740032976"),
("Ängholmen", "740031839"),
("Ängsvägen", "740032101"),
("Östra Torp", "740031795"),
)

# US3.3: Alternativen i dropdown menyn och motsvarande värden i Trafiklabs API
TRANSPORT_OPTIONS = ("Bus", "Train", "Ferry", "All")
TRANSPORT_MODES = ("BUS", "TRAIN", "BOAT", None)

#US4.1 Intervall för automatisk uppdatering i millisekunder
REFRESH_INTERVALL = 60_000  #I milisekunder

#US3.4 Här sparas inställningarna i en fil
SETTINGS_FILE = "settings.json"

class Application:
    def __init__(self):
        # Startar skärmen
        self.display, self.touch, self.handler = start_board()
        self.create_ui()

        #US3.4 Läser in sparade inställningar från fil och väljer de i dropdownen
        self.saved_stop_index, self.saved_transport_index = self.load_saved_settings()
        self.stop_dropdown.set_selected(self.saved_stop_index)
        self.transport_dropdown.set_selected(self.saved_transport_index)
        #----------------------------------------------------------------

        # Ansluter till Wi-Fi och hämtar första omgången avgångar
        self.connect_wifi()
        self.data_status = "Waiting for first update"
        self.fetch_trafiklab_data()

        #4.1 Här bärjar timern ticka när ESP32 startar
        self.refresh_timer = lv.timer_create(self.when_auto_refresh, REFRESH_INTERVALL, None)
        log("student application ready")

    #Här är en funktion som ändrar färgen på bakgrunden och texten på en tile, vi bytte ut till skolans logga färg, alla tiles är samma färg
    @staticmethod
    def apply_tile_colors(tile, label, dark):
        tile.set_style_bg_opa(lv.OPA.COVER, 0)
        tile.set_style_bg_color(
            lv.color_hex(0x033B4A if dark else 0x055065), 0
        )
        label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)


    # US4.3 (Wi-Fi & Data Status)
    # Funktionen som kollar systemets WIFI anslutning och uppdaterar texten
    def update_status(self):
        wifi_status = "Connected" if network.WLAN(network.STA_IF).isconnected() else "Disconnected"
        if hasattr(self, 'status_label'):
            self.status_label.set_text(f"Wi-Fi: {wifi_status}\nLive Data: {self.data_status}")


    @staticmethod
    def swedish_letters(text):
        for old, new in (("å", "a"), ("ä", "a"), ("ö", "o"), ("Å", "A"), ("Ä", "A"), ("Ö", "O")):
            text = text.replace(old, new)
        return text

    #US1.2B / US3.3 Hämtar live avgångar från Trafiklab och skriver ut dem på Departures
    def fetch_trafiklab_data(self):
        # Här kollas om makapären har WIFI annars visas felmeddelandet
        if not network.WLAN(network.STA_IF).isconnected():
            self.tile2_label.set_text("Wi-Fi is not connected.")
            self.data_status = "No Wi-Fi"
            self.update_status()
            return

        #US3.2B Vår valda hållplats. Läser av vald hållplats och dess area_id
        stop_index = self.stop_dropdown.get_selected() if hasattr(self, 'stop_dropdown') else 0
        stop_index = min(max(stop_index, 0), len(STATIONS) - 1)
        stop_name, area_id = STATIONS[stop_index]

        # US3.3 Läser av vald transport typ från dropdown 
        transport_index = self.transport_dropdown.get_selected() if hasattr(self, 'transport_dropdown') else 3
        transport_index = min(max(transport_index, 0), len(TRANSPORT_MODES) - 1)
        selected_mode = TRANSPORT_MODES[transport_index]
        self.tile2_label.set_text("Loading live data...")

        # U4.3 - 1 uppdaterar data status på Settings
        self.data_status = "Updated"
        self.update_status()

        # Hämtar data från trafiklab API url länken
        try:
            url = f"https://realtime-api.trafiklab.se/v1/departures/{area_id}?key={API_key}"
            response = urequests.get(url)
            data = response.json()
            response.close()

            lines = ["DEPARTURES", stop_name, ""]

            #US3.3 I denna for loop filtreras avgångarna beroende på den valda tranport typen man har valt, om man väljer "all" så visas alla avgångar
            matching_departures = []
            for dep in data.get("departures", []):
                route = dep.get("route", {})
                if selected_mode is None or route.get("transport_mode") == selected_mode:
                    matching_departures.append(dep)
            # Visar de 2 närmaste avgångarna
            for dep in matching_departures[:2]:
                route = dep.get("route", {})
                line = route.get("designation") or "?"
                direction = route.get("direction") or "Unknown"
                
                time_raw = dep.get("realtime") or dep.get("scheduled", "")
                time_text = time_raw[11:16] if len(time_raw) >= 16 else "--:--"
                status = "CANCELLED" if dep.get("canceled") else "LIVE" if dep.get("is_realtime") else "SCHEDULED"

                lines.append(f"{time_text}  Line {line}")
                lines.append(direction)
                lines.append(status)
                lines.append("")

            # Meddelandet som dycker upp om det inte finns avgångar för den valda transport typen
            if not matching_departures:
                lines.append("No departures found for the selected transport type.")

            #Källhänvinsing till Trafiklab 
            lines.append("Data: Trafiklab.se")
            self.tile2_label.set_text(self.swedish_letters("\n".join(lines)))
        except Exception as e:
            self.tile2_label.set_text("Error loading data:\n" + str(e)[:50])
            # U4.3 - 3 uppdaterar data status på Settings
            self.data_status = "Update failed"
            self.update_status()

    # US4.2 Körs när användaren trycker på Refresh knappen
    def when_refresh_clicked(self, _event):
        self.fetch_trafiklab_data()

    #4.1 För hämta ny trafik data när den gör en auto refresh, körs var 60:e sekund
    def when_auto_refresh(self, _timer):
        self.fetch_trafiklab_data()
    # Hjälpfunktion för att skapa knappar på skärmerna
    def action_button(self, parent, text, x, y, width, callback):
        button = lv.button(parent)
        button.set_size(width, 52)
        button.set_pos(x, y)
        button.set_style_bg_color(lv.color_hex(0x0B7688), 0)
        button.add_event_cb(callback, lv.EVENT.CLICKED, None)
        label = lv.label(button)
        label.set_text(text)
        label.set_style_text_font(lv.font_montserrat_20, 0)
        label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
        label.center()
        return button

    # US3.2B / US3.3
    # När användaren ändrar en dropdown, säger vi till dem via status texten att de måste trycka refresh för att se den nya datan.
    def on_settings_changed(self, _event):
        self.data_status = "Tap Refresh to update"
        self.update_status()

    #US3.4 Läser in tidigare sparade val från filen.
    # Det också om filen saknar eller innehåller fel värde då skickas stadnravärde 0 eller 3 tillbaka istället. 
    def load_saved_settings(self):
        try:
            with open(SETTINGS_FILE, "r") as f:
                settings = json.load(f)
                stop_index = int(settings.get("stop", 0))
                transport_index = int(settings.get("transport", 3))
                if stop_index not in range(len(STATIONS)): 
                    stop_index = 0
                if transport_index not in range(len(TRANSPORT_OPTIONS)): 
                    transport_index = 3
                return stop_index, transport_index
        except Exception:
            return 0, 3

    #US3.4 Hämtar de val som användaren just nu har gjort i dropdown menyn i inställningarna och sparar de i settings.json så att den minns till nästa restart.
    def when_save_settings_clicked(self, _event):
        settings = {
            "stop": self.stop_dropdown.get_selected(),
            "transport": self.transport_dropdown.get_selected(),
        }
        try:
            with open(SETTINGS_FILE, "w") as f:
                json.dump(settings, f)
            self.saved_stop_index = settings["stop"]
            self.saved_transport_index = settings["transport"]
            self.data_status = "Settings saved"
        except Exception:
            self.data_status = "Couldnt save settings"
        self.update_status()
    

    # 3.5 - 1 Återställer dropdown valen till de sparade standardinställningarna och också uppdaterar datan
    def when_reset_clicked(self, _event):
        self.stop_dropdown.set_selected(self.saved_stop_index)
        self.transport_dropdown.set_selected(self.saved_transport_index)
        self.stop_dropdown.send_event(lv.EVENT.VALUE_CHANGED, None)
        self.fetch_trafiklab_data()
    # ---------------------------------------------------

    def create_ui(self):
        'Function: Creates UI' 
        self.tileview = lv.tileview(lv.screen_active())
        self.tileview.set_size(600, 450)
        self.tileview.set_scrollbar_mode(lv.SCROLLBAR_MODE.OFF)

        # US2.1 Här skapas de fyra skärmarna.
        self.tile1 = self.tileview.add_tile(0, 0, lv.DIR.BOTTOM | lv.DIR.RIGHT)
        self.tile4 = self.tileview.add_tile(1, 0, lv.DIR.BOTTOM | lv.DIR.LEFT)
        self.tile2 = self.tileview.add_tile(0, 1, lv.DIR.TOP | lv.DIR.RIGHT)
        self.tile3 = self.tileview.add_tile(1, 1, lv.DIR.TOP | lv.DIR.LEFT)

        #US1.1 Startskärmen
        self.tile1_label = lv.label(self.tile1)
        self.tile1_label.set_text(
        "            Public Transport Info\n                         Version 1.2     \n                         Group 21 \n"
        "* Blediona Huskaj\n* Alexandros Salama\n* Alan Khalil\n"
        "* Alind Khudeeda\n* Leon Bonstrom\n* Ahmad lahm-Alajanje"
        )
        self.tile1_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.tile1_label.set_width(550)
        self.tile1_label.center()
        self.apply_tile_colors(self.tile1, self.tile1_label, False)

        #US1.2B Avgångs skärmen
        self.tile2_label = lv.label(self.tile2)
        self.tile2_label.set_text(
            "DEPARTURES\nLoading live data...\n\n"
            "Data: Trafiklab.se "
        )
        self.tile2_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.tile2_label.set_width(560)
        self.tile2_label.set_height(400)
        self.tile2_label.set_pos(40, 38)
        self.apply_tile_colors(self.tile2, self.tile2_label, False)

        #US3.4 Själva "Save" knappen
        self.action_button(self.tile3, "Save", 24, 340, 176, self.when_save_settings_clicked)
        

        # 3.5 - 2 Själva "Reset" knappen
        self.action_button(self.tile3, "Reset", 212, 340, 176, self.when_reset_clicked)
        

        #US3.1 Settings skärmen med alla inställningar
        settings_title = lv.label(self.tile3)
        settings_title.set_text("        Settings   ")
        settings_title.set_style_text_font(lv.font_montserrat_28, 0)
        self.apply_tile_colors(self.tile3, settings_title, False)
        settings_title.set_pos(150, 20)

        #US4.2 Själva "Refresh" knappen
        self.action_button(self.tile3, "Refresh",400,340,176, self.when_refresh_clicked)

        # US4.3: Wi-Fi och datastatus
        # Detta gör så att användaren kan kan se nätverkstatusen samt live data statusen på inställningarna
        self.status_label = lv.label(self.tile3)
        self.status_label.set_text("Wi-Fi: checking..\nLive Data: waiting..")
        self.status_label.set_style_text_font(lv.font_montserrat_20, 0)
        self.status_label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
        self.status_label.set_pos(40, 230)
        

        #US5.1 Journey skärm
        self.tile4_label = lv.label(self.tile4)
        self.tile4_label.set_text("       Journey Selection     ")
        self.tile4_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.apply_tile_colors(self.tile4, self.tile4_label, False)
        self.tile4_label.set_pos(150, 20)

        # US3.2B Val av hållplats via dropwdown
        stop_label = lv.label(self.tile3)
        stop_label.set_text("Choose a stop station:")
        stop_label.set_style_text_font(lv.font_montserrat_20, 0)
        stop_label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
        stop_label.set_pos(40, 60)
        self.stop_dropdown = lv.dropdown(self.tile3)
        self.stop_dropdown.set_options(self.swedish_letters("\n".join(name for name, _ in STATIONS)))
        self.stop_dropdown.set_size(520, 48)
        self.stop_dropdown.set_pos(40, 88)
        self.stop_dropdown.add_event_cb(self.on_settings_changed, lv.EVENT.VALUE_CHANGED, None)
        
        #US3.3 Här väljs transporttyp dvs bus, tåg osv, via dropdown
        transport_label = lv.label(self.tile3)
        transport_label.set_text("Choose a transport type")
        transport_label.set_style_text_font(lv.font_montserrat_20, 0)
        transport_label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
        transport_label.set_pos(40, 145)
        self.transport_dropdown = lv.dropdown(self.tile3)
        self.transport_dropdown.set_options("\n".join(TRANSPORT_OPTIONS))
        self.transport_dropdown.set_size(520, 48)
        self.transport_dropdown.set_pos(40, 173)
        self.transport_dropdown.add_event_cb(
            self.on_settings_changed, lv.EVENT.VALUE_CHANGED, None
        )
        
        # Indikatorer för användaren som visar åt vilket håll man ska swipa
        self.add_swipe_indicator(self.tile1, f"Journey {lv.SYMBOL.RIGHT}", 450, 410)
        self.add_swipe_indicator(self.tile1, f"{lv.SYMBOL.DOWN} Departures", 40, 410)

        self.add_swipe_indicator(self.tile4, f"{lv.SYMBOL.LEFT} Start", 40, 410)
        self.add_swipe_indicator(self.tile4, f"{lv.SYMBOL.DOWN} Settings", 450, 410)

        self.add_swipe_indicator(self.tile2, f"{lv.SYMBOL.UP} Start", 40, 10)
        self.add_swipe_indicator(self.tile2, f"Settings {lv.SYMBOL.RIGHT}", 450, 10)

        self.add_swipe_indicator(self.tile3, f"{lv.SYMBOL.UP} Journey", 450, 10)
        self.add_swipe_indicator(self.tile3, f"{lv.SYMBOL.LEFT} Departures", 40, 10)

    # Skapar själva texten som skrivs i hörnet för visa navigationen
    def add_swipe_indicator(self, parent, text, x, y):
        # Svajp indikator
        indicator = lv.label(parent)
        indicator.set_text(text)
        indicator.set_style_text_font(lv.font_montserrat_16, 0)
        indicator.set_style_text_color(lv.color_hex(0x88CCDD), 0)  # Ljusare blå ton så att man tydlig ser pilen
        indicator.set_pos(x, y)
        return indicator

    @staticmethod
    def connect_wifi():
        'Function: Connects to WiFi'
        log("connecting to Wi-Fi SSID: " + WIFI_SSID)
        station = network.WLAN(network.STA_IF)
        station.active(True)
        station.connect(WIFI_SSID, WIFI_PASSWORD)
        started = time.ticks_ms()
        while (not station.isconnected() and
               time.ticks_diff(time.ticks_ms(), started) < 15_000):
            time.sleep_ms(250)
        log("Wi-Fi connected" if station.isconnected()
            else "Wi-Fi could not connect (timeout)")

try:
    app = Application()
except Exception as error:
    log("FATAL: %r" % (error,))
    sys.print_exception(error)
    raise