import streamlit as st
import pandas as pd

# =====================================================
# ⚠️ UWAGA:
# Dane resetują się przy każdej interakcji (brak sesji/pliku)
# =====================================================

# --- STAN RZECZYWISTY MAGAZYNU ---
# {nazwa_towaru: ilość}
towary_magazynu = {
    "Laptop Dell": 5,
    "Monitor LG": 12,
    "Klawiatura Mechaniczna": 8
}

# --- STAN DOCELOWY ---
stan_magazynu_docelowy = {
    "Laptop Dell": 10,
    "Monitor LG": 12,
    "Myszka Logitech": 15,
    "Klawiatura Mechaniczna": 5,
    "Podkładka Gamingowa": 20
}

# =====================================================
# FUNKCJE
# =====================================================

def dodaj_towar(nazwa, ilosc):
    if not nazwa or ilosc <= 0:
        return False, "Podaj poprawną nazwę i ilość > 0"

    if nazwa in towary_magazynu:
        towary_magazynu[nazwa] += ilosc
        return True, f"Zwiększono *{nazwa}* o {ilosc} szt."
    else:
        towary_magazynu[nazwa] = ilosc
        return True, f"Dodano nowy towar *{nazwa}* ({ilosc} szt.)"


def usun_towar(nazwa, ilosc):
    if nazwa not in towary_magazynu:
        return False, "Towar nie istnieje"

    if ilosc > towary_magazynu[nazwa]:
        return False, "Za mało sztuk w magazynie"

    if ilosc == towary_magazynu[nazwa]:
        del towary_magazynu[nazwa]
        return True, f"Usunięto cały towar *{nazwa}*"
    else:
        towary_magazynu[nazwa] -= ilosc
        return True, f"Usunięto {ilosc} szt. *{nazwa}*"


def sprawdz_braki():
    braki = []
    for towar, docelowo in stan_magazynu_docelowy.items():
        aktualnie = towary_magazynu.get(towar, 0)
        if aktualnie < docelowo:
            braki.append({
                "Towar": towar,
                "Brakuje": docelowo - aktualnie,
                "Stan aktualny": aktualnie,
                "Stan docelowy": docelowo
            })
    return braki


# =====================================================
# UI STREAMLIT
# =====================================================

st.set_page_config("📦 Prosty Magazyn", layout="centered")
st.title("📦 Prosty Magazyn – Streamlit")

st.caption(
    "⚠️ Dane nie są zapisywane — po każdej interakcji "
    "magazyn wraca do stanu początkowego."
)

# -----------------------------------------------------
# BRAKI MAGAZYNOWE
# -----------------------------------------------------

st.header("🚨 Braki magazynowe")

braki = sprawdz_braki()
if braki:
    st.dataframe(pd.DataFrame(braki), hide_index=True, use_container_width=True)
else:
    st.success("Brak braków – stan OK")

st.divider()

# -----------------------------------------------------
# DODAWANIE
# -----------------------------------------------------

st.header("➕ Dodaj towar")

with st.form("dodaj"):
    col1, col2 = st.columns(2)
    with col1:
        nazwa = st.text_input("Nazwa towaru")
    with col2:
        ilosc = st.number_input("Ilość", min_value=1, value=1)

    if st.form_submit_button("Dodaj"):
        ok, msg = dodaj_towar(nazwa.strip(), ilosc)
        st.success(msg) if ok else st.error(msg)

# -----------------------------------------------------
# USUWANIE
# -----------------------------------------------------

st.header("➖ Usuń towar")

if towary_magazynu:
    with st.form("usun"):
        col3, col4 = st.columns(2)
        with col3:
            towar = st.selectbox("Towar", list(towary_magazynu.keys()))
        with col4:
            max_ilosc = towary_magazynu[towar]
            ilosc_u = st.number_input(
                "Ilość", min_value=1, max_value=max_ilosc, value=1
            )

        if st.form_submit_button("Usuń"):
            ok, msg = usun_towar(towar, ilosc_u)
            st.success(msg) if ok else st.error(msg)
else:
    st.info("Magazyn jest pusty")

st.divider()

# -----------------------------------------------------
# STAN MAGAZYNU
# -----------------------------------------------------

st.header("📋 Stan magazynu")

if towary_magazynu:
    df = pd.DataFrame([
        {"Towar": k, "Ilość": v}
        for k, v in towary_magazynu.items()
    ])
    st.dataframe(df, hide_index=True, use_container_width=True)
else:
    st.info("Brak towarów")

st.markdown(f"*Liczba unikalnych towarów:* {len(towary_magazynu)}")
