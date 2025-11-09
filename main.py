import random
from flask import Flask, render_template, request, session, jsonify

# --- Flask alkalmazás beállítása ---
app = Flask(__name__)
# A 'session' működéséhez elengedhetetlen egy titkos kulcs.
app.secret_key = 'trefort_titkos_kulcs_!2024$'


# --- Állandók ---

# A Trefort szakok listája
SZAKOK = [
    "Szoftverfejlesztő és tesztelő",
    "Informatikai rendszerüzemeltető"
]

# A magyar ABC (35 karakter)
MAGYAR_ABC = "AÁBCDEÉFGHIÍJKLMNOÓÖŐPQRSTUÚÜŰVWXYZ"


# --- Titkosító Függvény ---

def cezar_kodolo(szoveg, eltolas, abc):
    """Lekódolja a szöveget a Cézár-kóddal a megadott ABC és eltolás szerint."""
    titkos_szoveg = ""
    abc_hossz = len(abc)
    
    for karakter in szoveg:
        karakter_upper = karakter.upper()
        
        if karakter_upper in abc:
            eredeti_index = abc.find(karakter_upper)
            # Kiszámoljuk az új indexet (az eltolással)
            uj_index = (eredeti_index + eltolas) % abc_hossz
            uj_karakter = abc[uj_index]
            
            # Visszaállítjuk az eredeti kis/nagybetűs állapotot
            if karakter.islower():
                titkos_szoveg += uj_karakter.lower()
            else:
                titkos_szoveg += uj_karakter
        else:
            # Ha a karakter nincs az ABC-ben (pl. szóköz, '-'), változatlanul hagyjuk
            titkos_szoveg += karakter
            
    return titkos_szoveg


# --- Weboldal Útvonalak (Routes) ---

@app.route('/')
def index():
    """A főoldal betöltése."""
    
    # Véletlenszerű eltolás választása
    eltolas = random.randint(3, 10)
    
    # Válassz EGYETLEN véletlenszerű szakot a listából
    eredeti_szak = random.choice(SZAKOK)
    
    # A munkamenetben tároljuk az eltolást és az EGYETLEN helyes választ
    session['eltolas'] = eltolas
    session['eredeti_szak'] = eredeti_szak
    
    # Csak azt az egy szakot titkosítjuk
    titkos_szak = cezar_kodolo(eredeti_szak, eltolas, MAGYAR_ABC)
    
    # Az 'index.html' template betöltése a titkosított adattal ÉS az eltolással
    return render_template('index.html', titkos_szak=titkos_szak, eltolas=eltolas)


@app.route('/ellenorzes', methods=['POST'])
def ellenorzes():
    """A felhasználó által beküldött megoldás ellenőrzése."""
    
    # A felhasználótól kapott JSON adat
    user_tipp = request.json.get('tipp', '')
    
    # Az EGYETLEN helyes megoldás lekérése a session-ből
    eredeti_szak = session.get('eredeti_szak', '')
    
    # Ellenőrzés (kis- és nagybetűket, szóközöket normalizálva)
    tipp_normalizalt = user_tipp.strip().lower()
    eredeti_normalizalt = eredeti_szak.strip().lower()
    
    helyes = (tipp_normalizalt == eredeti_normalizalt)

    # Válasz küldése a weboldalnak JSON formátumban
    return jsonify({'siker': helyes})


# --- Alkalmazás futtatása ---
if __name__ == '__main__':
    app.run()
    FlaskUI(app=app, server="flask").run()