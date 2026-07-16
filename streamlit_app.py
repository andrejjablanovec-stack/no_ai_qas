import streamlit as st

# ==========================
# NASTAVITEV STRANI
# ==========================

st.set_page_config(
    page_title="QAS-99 Ocenjevalnik",
    page_icon="📋",
    layout="wide"
)

st.title("📋 QAS-99 Ocenjevalnik vprašanj")

st.markdown("""
Orodje za demonstracijsko ocenjevanje anketnih vprašanj po metodologiji **QAS-99**.
""")

# ==========================
# FUNKCIJA ZA OCENO
# ==========================

def evaluate_question(question, categories):

    q = question.lower()

    results = []

    # Q1c
    if len(question) > 180:
        results.append(
            ("Q1c", "DA",
             "Vprašanje je precej dolgo in lahko oteži razumevanje.")
        )
    else:
        results.append(
            ("Q1c", "NE",
             "Ni zaznane težave.")
        )

    # Q3a
    if len(question) > 120:
        results.append(
            ("Q3a", "DA",
             "Vprašanje bi bilo mogoče zapisati bolj jedrnato.")
        )
    else:
        results.append(
            ("Q3a", "NE",
             "Ni zaznane težave.")
        )

    # Q3c
    ambiguous_words = [
        "pogosto",
        "redno",
        "veliko",
        "malo",
        "ustrezno",
        "primerno",
        "občasno",
        "včasih"
    ]

    if any(word in q for word in ambiguous_words):
        results.append(
            ("Q3c", "DA",
             "Vprašanje vsebuje možne dvoumne izraze.")
        )
    else:
        results.append(
            ("Q3c", "NE",
             "Ni zaznane težave.")
        )

    # Q3d
    time_words = [
        "zadnjih",
        "v zadnjem",
        "letu",
        "mesecu",
        "tednu",
        "dnevu"
    ]

    if not any(word in q for word in time_words):
        results.append(
            ("Q3d", "DA",
             "Časovni okvir ni jasno opredeljen.")
        )
    else:
        results.append(
            ("Q3d", "NE",
             "Ni zaznane težave.")
        )

    # Q4c
    if " in " in q:
        results.append(
            ("Q4c", "DA",
             "Vprašanje lahko vsebuje več vsebinskih trditev hkrati.")
        )
    else:
        results.append(
            ("Q4c", "NE",
             "Ni zaznane težave.")
        )

    # Q6a
    sensitive_words = [
        "plača",
        "dohodek",
        "zdravje",
        "politika",
        "vera"
    ]

    if any(word in q for word in sensitive_words):
        results.append(
            ("Q6a", "DA",
             "Vprašanje se dotika potencialno občutljive teme.")
        )
    else:
        results.append(
            ("Q6a", "NE",
             "Ni zaznane težave.")
        )

    # Q7
    if categories.strip():

        category_list = []

        for c in categories.split("\n"):
            c = c.strip()
            if c:
                category_list.append(c)

        if len(category_list) < 3:
            results.append(
                ("Q7f", "DA",
                 "Možno je, da manjkajo pomembne kategorije odgovorov.")
            )
        else:
            results.append(
                ("Q7f", "NE",
                 "Ni zaznane težave.")
            )

    else:
        results.append(
            ("Q7a", "DA",
             "Vprašanje je odprtega tipa; preverite, ali je to res potrebno.")
        )

    # ======================
    # IZPIS
    # ======================

    output = "# OCENA QAS-99\n\n"

    for code, answer, comment in results:

        output += f"## {code}\n\n"
        output += f"**{answer}**\n\n"
        output += f"{comment}\n\n"

    output += """
# Povzetek

Vprašanje je bilo pregledano z uporabo demonstracijskih pravil, ki posnemajo logiko metodologije QAS-99.

# Splošni komentarji

Priporočljivo je preveriti:

- jasnost formulacije,
- enoznačnost pomena,
- ustreznost časovnega obdobja,
- kakovost kategorij odgovorov.

# Predlagana izboljšana različica vprašanja

Preoblikujte vprašanje tako, da bo kratko, jasno, vsebovalo opredeljeno časovno obdobje in uporabljalo nedvoumne izraze.
"""

    return output


# ==========================
# UPORABNIŠKI VMESNIK
# ==========================

tab1, tab2 = st.tabs([
    "Oceni vprašanje",
    "O aplikaciji"
])

with tab1:

    st.subheader("Vnos vprašanja")

    question = st.text_area(
        "Besedilo vprašanja",
        height=120
    )

    categories = st.text_area(
        "Kategorije odgovorov (vsaka v svoji vrstici)",
        height=120
    )

    if st.button("Oceni vprašanje"):

        if not question.strip():
            st.warning("Najprej vnesite vprašanje.")
        else:

            result = evaluate_question(
                question,
                categories
            )

            st.markdown("---")
            st.markdown(result)

with tab2:

    st.markdown("""
### Orodje

To je demonstracijska različica ocenjevalnika vprašanj po metodologiji QAS-99.

### Kaj preverja?

- jasnost vprašanja,
- dolžino vprašanja,
- možne dvoumnosti,
- časovni okvir,
- občutljivost teme,
- kategorije odgovorov.

### Namen

Demonstracija koncepta QAS-99 v okolju Streamlit.
""")
