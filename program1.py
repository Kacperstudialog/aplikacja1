import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# --- WYMAGANIA / REQUIREMENTS (utwórz plik requirements.txt z tą zawartością): ---
# streamlit
# matplotlib
# -------------------------------------------------------------------------

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Świąteczny Generator 🎅", layout="centered")
st.title("Wesołych Świąt! 🎅")
st.write("Dostosuj swoją świąteczną kartkę za pomocą panelu bocznego!")

# Panel boczny (Sidebar) do kontroli parametrów
st.sidebar.header("Ustawienia obrazka")

# 1. Kolor skóry
kolor_skory = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#ffdbac")

# 2. Liczba prezentów
liczba_prezentow = st.sidebar.slider("Liczba prezentów", min_value=1, max_value=8, value=4)

# 3. Liczba płatków śniegu
liczba_sniegu = st.sidebar.slider("Ilość śniegu", min_value=10, max_value=300, value=150)

# 4. Kolor tła
kolor_tla = st.sidebar.color_picker("Kolor nieba (tła)", "#123456")

# Funkcja rysująca koło
def kolo(ax, x, y, r, kolor):
    figura = patches.Circle((x, y), r, color=kolor)
    ax.add_patch(figura)

# Funkcja rysująca prostokąt
def prostokat(ax, x, y, szer, wys, kolor):
    figura = patches.Rectangle((x, y), szer, wys, color=kolor)
    ax.add_patch(figura)

# Funkcja rysująca śnieg
def snieg(ax, liczba):
    # Używamy stałego seeda dla śniegu, aby płatki nie skakały przy każdej zmianie sliderów
    random.seed(42)
    for i in range(liczba):
        x = random.uniform(0, 10)
        y = random.uniform(0, 10)
        rozmiar = random.uniform(10, 50)

        if rozmiar > 30:
            kolor = "white"
        else:
            kolor = "lightblue"

        ax.scatter(x, y, s=rozmiar, color=kolor)

# Funkcja rysująca Mikołaja z parametrem koloru skóry
def mikolaj(ax, skin_color):
    # Czerwony strój
    prostokat(ax, 3.5, 2, 3, 3, "red")

    # Pas
    prostokat(ax, 3.5, 2.8, 3, 0.3, "black")
    prostokat(ax, 4.8, 2.75, 0.5, 0.4, "gold")

    # Głowa (użycie wybranego koloru skóry)
    kolo(ax, 5, 5.8, 1, skin_color)

    # Broda
    broda = patches.Polygon(
        [(4.1, 5.4), (5.9, 5.4),
         (5.5, 4.1), (5, 3.8),
         (4.5, 4.1)],
        color="white"
    )
    ax.add_patch(broda)

    # Oczy
    kolo(ax, 4.65, 6, 0.08, "black")
    kolo(ax, 5.35, 6, 0.08, "black")

    # Nos
    kolo(ax, 5, 5.7, 0.15, "red")

    # Czapka
    czapka = patches.Polygon(
        [(4, 6.5), (6, 6.5), (5.3, 8)],
        color="red"
    )
    ax.add_patch(czapka)

    # Pompon i brzeg czapki
    kolo(ax, 5.3, 8, 0.2, "white")
    prostokat(ax, 4, 6.4, 2, 0.3, "white")

    # Ręce
    prostokat(ax, 2.8, 3.5, 0.7, 0.3, "red")
    prostokat(ax, 6.5, 3.5, 0.7, 0.3, "red")

    # Rękawiczki
    kolo(ax, 2.8, 3.65, 0.25, "black")
    kolo(ax, 7.2, 3.65, 0.25, "black")

    # Nogi
    prostokat(ax, 4, 1, 0.7, 1, "black")
    prostokat(ax, 5.3, 1, 0.7, 1, "black")

    # Buty
    prostokat(ax, 3.8, 0.8, 1, 0.3, "black")
    prostokat(ax, 5.2, 0.8, 1, 0.3, "black")

# Funkcja rysująca worek prezentów
def prezenty(ax, n_presents):
    # Duży worek
    worek = patches.Ellipse(
        (8, 2.5), 2, 2.8,
        color="saddlebrown"
    )
    ax.add_patch(worek)

    # Wiązanie worka
    kolo(ax, 8, 4, 0.3, "gold")

    # Kolorowe prezenty generowane na podstawie suwaka
    kolory = ["green", "blue", "yellow", "purple", "orange", "magenta", "cyan", "pink"]

    for i in range(min(n_presents, len(kolory))):
        kolor = kolory[i]

        # Przesunięcie i pozycjonowanie prezentów
        x_pos = 7.1 + (i % 4) * 0.45
        y_pos = 1.5 - (i // 4) * 0.6
        
        prostokat(
            ax, x_pos, y_pos,
            0.4, 0.4, kolor
        )

        if i % 2 == 0:
            prostokat(
                ax, x_pos + 0.15, y_pos,
                0.1, 0.4, "gold"
            )

# Inicjalizacja wykresu matplotlib
fig, ax = plt.subplots(figsize=(10, 8))

# Ustawienia tła z wybranym kolorem
ax.set_facecolor(kolor_tla)
fig.patch.set_facecolor(kolor_tla)

# Generowanie stałych elementów
snieg(ax, liczba_sniegu)

# Choinka
prostokat(ax, 0.8, 0.5, 0.3, 1, "brown")

for i in range(3):
    trojkat = patches.Polygon(
        [(0.2, 1.5 + i),
         (1.7, 1.5 + i),
         (0.95, 3 + i)],
        color="green"
    )
    ax.add_patch(trojkat)

# Bombki na choince (stały seed, aby bombki nie migotały przy każdej zmianie parametrów)
random.seed(10)
for i in range(10):
    x = random.uniform(0.4, 1.5)
    y = random.uniform(2, 4.2)
    kolor = "red" if i % 2 == 0 else "gold"
    kolo(ax, x, y, 0.08, kolor)

# Rysowanie postaci z dynamicznymi parametrami
mikolaj(ax, kolor_skory)
prezenty(ax, liczba_prezentow)

# Śnieg na ziemi
prostokat(ax, 0, 0, 10, 0.5, "white")

# Ustawienia osi
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")

# Przekazanie wykresu do aplikacji Streamlit
st.pyplot(fig)
