import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# =========================================================================
# WYMAGANIA / REQUIREMENTS (Utwórz plik 'requirements.txt' na GitHubie):
#
# streamlit
# matplotlib
# =========================================================================

# Konfiguracja strony Streamlit
st.set_page_config(
    page_title="Świąteczny Generator Kartek 🎅",
    page_icon="🎄",
    layout="centered"
)

st.title("🎄 Interaktywny Kreator Kartek Świątecznych 🎅")
st.write("Spersonalizuj swoją kartkę świąteczną, pobierz ją lub podziel się ze znajomymi!")

# Panel boczny (Sidebar) do kontroli parametrów
st.sidebar.header("🎨 Kreator Kartki")

# 1. Personalizacja tekstu
napis_zyczenia = st.sidebar.text_input("Twoje życzenia na kartce", "Wesołych Świąt!")
kolor_tekstu = st.sidebar.color_picker("Kolor tekstu życzeń", "#FFFFFF")

# 2. Wybór koloru skóry Mikołaja
kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja", "#FFDBAC")

# 3. Liczba prezentów
liczba_prezentow = st.sidebar.slider("Liczba prezentów pod choinką i w worku", min_value=1, max_value=8, value=5)

# 4. Liczba płatków śniegu
liczba_sniegu = st.sidebar.slider("Ilość prószącego śniegu", min_value=10, max_value=300, value=150)

# 5. Wybór koloru świątecznego nieba
kolor_tla = st.sidebar.color_picker("Kolor świątecznego nieba", "#0D1B2A")

# Funkcje pomocnicze do rysowania kształtów
def kolo(ax, x, y, r, kolor):
    figura = patches.Circle((x, y), r, color=kolor, zorder=3)
    ax.add_patch(figura)

def prostokat(ax, x, y, szer, wys, kolor):
    figura = patches.Rectangle((x, y), szer, wys, color=kolor, zorder=3)
    ax.add_patch(figura)

def gwiazda(ax, x, y, rozmiar, kolor):
    # Rysowanie gwiazdy na szczycie choinki za pomocą wielokąta
    points = [
        (x, y + rozmiar),
        (x + rozmiar*0.22, y + rozmiar*0.22),
        (x + rozmiar*0.95, y + rozmiar*0.22),
        (x + rozmiar*0.36, y - rozmiar*0.18),
        (x + rozmiar*0.59, y - rozmiar*0.9),
        (x, y - rozmiar*0.45),
        (x - rozmiar*0.59, y - rozmiar*0.9),
        (x - rozmiar*0.36, y - rozmiar*0.18),
        (x - rozmiar*0.95, y + rozmiar*0.22),
        (x - rozmiar*0.22, y + rozmiar*0.22)
    ]
    figura = patches.Polygon(points, color=kolor, zorder=5)
    ax.add_patch(figura)

# Funkcja rysująca śnieg
def snieg(ax, liczba):
    random.seed(42)  # Stały seed, aby śnieg nie przemieszczał się chaotycznie przy zmianie parametrów
    for _ in range(liczba):
        x = random.uniform(0, 10)
        y = random.uniform(0.5, 10)
        rozmiar = random.uniform(10, 60)
        kolor = "white" if rozmiar > 30 else "#E0F2FE"
        ax.scatter(x, y, s=rozmiar, color=kolor, alpha=0.8, edgecolors='none', zorder=2)

# Funkcja rysująca Mikołaja
def mikolaj(ax, skin_color):
    # Czerwony płaszcz
    prostokat(ax, 3.5, 2, 3, 3, "#C1121F")
    # Białe futerko na dole i wzdłuż płaszcza
    prostokat(ax, 3.5, 2, 3, 0.4, "white")
    prostokat(ax, 4.75, 2.4, 0.5, 2.6, "white")

    # Pas z klamrą
    prostokat(ax, 3.5, 2.8, 3, 0.4, "#111111")
    prostokat(ax, 4.6, 2.7, 0.8, 0.6, "#FDF0D5")
    prostokat(ax, 4.75, 2.85, 0.5, 0.3, "#111111")

    # Głowa
    kolo(ax, 5, 5.8, 0.9, skin_color)

    # Broda
    broda = patches.Polygon(
        [(4.1, 5.5), (5.9, 5.5), (5.5, 4.0), (5.0, 3.6), (4.5, 4.0)],
        color="#F8F9FA",
        zorder=4
    )
    ax.add_patch(broda)

    # Rumieńce i twarz
    kolo(ax, 4.5, 5.7, 0.15, "#F3A712")
    kolo(ax, 5.5, 5.7, 0.15, "#F3A712")
    # Oczy
    kolo(ax, 4.7, 5.9, 0.07, "black")
    kolo(ax, 5.3, 5.9, 0.07, "black")
    # Nos
    kolo(ax, 5, 5.7, 0.12, "#E63946")

    # Czapka mikołajowa
    czapka = patches.Polygon(
        [(3.9, 6.4), (6.1, 6.4), (5.3, 8.2)],
        color="#C1121F",
        zorder=4
    )
    ax.add_patch(czapka)
    prostokat(ax, 3.9, 6.3, 2.2, 0.35, "white")
    kolo(ax, 5.3, 8.2, 0.25, "white")

    # Ręce
    prostokat(ax, 2.6, 3.5, 0.9, 0.4, "#C1121F")
    prostokat(ax, 6.5, 3.5, 0.9, 0.4, "#C1121F")
    kolo(ax, 2.6, 3.7, 0.25, "#222222")
    kolo(ax, 7.4, 3.7, 0.25, "#222222")

    # Nogi i buty
    prostokat(ax, 4.0, 0.8, 0.7, 1.2, "#111111")
    prostokat(ax, 5.3, 0.8, 0.7, 1.2, "#111111")
    prostokat(ax, 3.7, 0.6, 1.0, 0.35, "#222222")
    prostokat(ax, 5.3, 0.6, 1.0, 0.35, "#222222")

# Funkcja rysująca prezenty
def prezenty(ax, n_presents):
    # Worek Świętego Mikołaja
    worek = patches.Ellipse((8.2, 2.2), 1.9, 2.4, color="#8B5A2B", zorder=3)
    ax.add_patch(worek)
    kolo(ax, 8.2, 3.3, 0.25, "#D4AF37")

    # Paleta świątecznych kolorów dla paczek
    kolory = ["#2A9D8F", "#457B9D", "#E9C46A", "#8338EC", "#F77F00", "#D62828", "#00B4D8", "#9B5DE5"]

    for i in range(min(n_presents, len(kolory))):
        kolor = kolory[i]
        # Układanie prezentów pod choinką i przy worku
        x_pos = 7.1 + (i % 4) * 0.45
        y_pos = 1.0 - (i // 4) * 0.5

        # Pudełko
        prostokat(ax, x_pos, y_pos, 0.4, 0.4, kolor)
        # Wstążka pozioma i pionowa
        prostokat(ax, x_pos + 0.17, y_pos, 0.06, 0.4, "#FDF0D5")
        prostokat(ax, x_pos, y_pos + 0.17, 0.4, 0.06, "#FDF0D5")

# Inicjalizacja i generowanie rysunku
fig, ax = plt.subplots(figsize=(10, 8.5))
ax.set_facecolor(kolor_tla)
fig.patch.set_facecolor(kolor_tla)

# 1. Rysowanie śniegu
snieg(ax, liczba_sniegu)

# 2. Rysowanie choinki
prostokat(ax, 0.9, 0.5, 0.35, 1.0, "#5C4033") # pień
for i in range(4):
    szerokosc_warstwy = 2.0 - i * 0.4
    dolny_lewy_x = 1.1 - szerokosc_warstwy / 2
    prawy_x = 1.1 + szerokosc_warstwy / 2
    trojkat = patches.Polygon(
        [(dolny_lewy_x, 1.2 + i * 1.1),
         (prawy_x, 1.2 + i * 1.1),
         (1.1, 2.6 + i * 1.1)],
        color="#0F4C5C",
        zorder=3
    )
    ax.add_patch(trojkat)

# Gwiazda na choince
gwiazda(ax, 1.1, 5.8, 0.35, "#FFD700")

# Kolorowe bombki
random.seed(99)
for _ in range(12):
    bx = random.uniform(0.3, 1.8)
    by = random.uniform(1.4, 5.2)
    b_kolor = random.choice(["#E63946", "#FFD700", "#3A86C8", "#FF007F"])
    kolo(ax, bx, by, 0.09, b_kolor)

# 3. Rysowanie Mikołaja i prezentów
mikolaj(ax, kolor_skory)
prezenty(ax, liczba_prezentow)

# 4. Zimowa zaspa śnieżna (ziemia)
prostokat(ax, 0, 0, 10, 0.6, "#F8F9FA")

# Dodanie spersonalizowanego napisu na niebie
ax.text(
    5.0, 9.1, napis_zyczenia,
    fontsize=24,
    fontweight='bold',
    color=kolor_tekstu,
    ha='center',
    va='center',
    zorder=5,
    fontname='sans-serif'
)

# Formatowanie obszaru wykresu
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")

# Wyświetlenie obrazu w aplikacji Streamlit
st.pyplot(fig)
