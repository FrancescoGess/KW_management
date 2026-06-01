import streamlit as st
import pandas as pd

#creo json di documenti simulati

DOCUMENTS = [
    {
        "id": "DOC-001",
        "nome": "Manuale Operativo Customer Care",
        "categoria": "Procedure",
        "formato": "PDF",
        "pagine": 42,
        "ultima_modifica": "2026-03-15",
        "indicizzato": True,
        "tag": ["procedure", "onboarding", "generale"],
        "descrizione": "Guida completa alle procedure operative per gli agenti CC: gestione ticket, escalation, SLA.",
    },
    {
        "id": "DOC-002",
        "nome": "Script Vendita – Canale Chat Privata",
        "categoria": "Script",
        "formato": "DOCX",
        "pagine": 18,
        "ultima_modifica": "2026-04-02",
        "indicizzato": True,
        "tag": ["vendita", "chat privata", "script"],
        "descrizione": "Script conversazionali approvati per la vendita su canale chat privata, con gestione obiezioni.",
    },
    {
        "id": "DOC-003",
        "nome": "Script Vendita – Canale Telefonico",
        "categoria": "Script",
        "formato": "DOCX",
        "pagine": 22,
        "ultima_modifica": "2026-04-02",
        "indicizzato": True,
        "tag": ["vendita", "telefono", "script"],
        "descrizione": "Script per operatori telefonici con flow decisionale e risposte pre-approvate.",
    },
    {
        "id": "DOC-004",
        "nome": "Procedure Gestione Reclami",
        "categoria": "Procedure",
        "formato": "PDF",
        "pagine": 14,
        "ultima_modifica": "2026-02-20",
        "indicizzato": True,
        "tag": ["reclami", "escalation", "rimborsi"],
        "descrizione": "Iter completo per la gestione dei reclami: classificazione, tempistiche, escalation e rimborsi.",
    },
    {
        "id": "DOC-005",
        "nome": "Catalogo Offerte Q2 2026",
        "categoria": "Offerte",
        "formato": "XLSX",
        "pagine": 8,
        "ultima_modifica": "2026-04-10",
        "indicizzato": True,
        "tag": ["offerte", "prezzi", "Q2"],
        "descrizione": "Elenco completo delle offerte attive nel secondo trimestre 2026 con prezzi, canali e target.",
    },
    {
        "id": "DOC-006",
        "nome": "Regolamento Privacy & GDPR Interno",
        "categoria": "Compliance",
        "formato": "PDF",
        "pagine": 31,
        "ultima_modifica": "2025-11-05",
        "indicizzato": True,
        "tag": ["gdpr", "privacy", "compliance"],
        "descrizione": "Policy interna per il trattamento dei dati clienti conforme al GDPR, con casistiche operative.",
    },
    {
        "id": "DOC-007",
        "nome": "FAQ Agenti – Domande Frequenti",
        "categoria": "FAQ",
        "formato": "MD",
        "pagine": 6,
        "ultima_modifica": "2026-05-01",
        "indicizzato": True,
        "tag": ["faq", "supporto", "quickref"],
        "descrizione": "Raccolta delle domande più frequenti dagli agenti con risposte validate dal team di qualità.",
    },
    {
        "id": "DOC-008",
        "nome": "Onboarding Nuovi Agenti 2026",
        "categoria": "HR",
        "formato": "PDF",
        "pagine": 27,
        "ultima_modifica": "2026-01-10",
        "indicizzato": False,
        "tag": ["onboarding", "hr", "formazione"],
        "descrizione": "Percorso di inserimento per nuovi agenti: strumenti, accessi, affiancamento e valutazione.",
    },
    {
        "id": "DOC-009",
        "nome": "Report KPI Customer Care – Aprile 2026",
        "categoria": "Report",
        "formato": "XLSX",
        "pagine": 5,
        "ultima_modifica": "2026-05-03",
        "indicizzato": False,
        "tag": ["kpi", "report", "performance"],
        "descrizione": "Metriche mensili: CSAT, FCR, AHT, ticket aperti/chiusi per canale.",
    },
]

FORMATO_ICON = {
    "PDF":  "🔴",
    "DOCX": "🔵",
    "XLSX": "🟢",
    "MD":   "⚪",
}

CATEGORIA_COLOR = {
    "Procedure":  "#0369A1",
    "Script":     "#0D9488",
    "Offerte":    "#7C3AED",
    "Compliance": "#B45309",
    "FAQ":        "#059669",
    "HR":         "#DC2626",
    "Report":     "#475569",
}



def show_knowledge_base():
    st.title("📚 Knowledge Base")
    st.caption("Documenti aziendali indicizzati e disponibili per l'AI Agent interno.")

    # ── KPI bar ──────────────────────────────────────────────────────
    totale      = len(DOCUMENTS)
    indicizzati = sum(1 for d in DOCUMENTS if d["indicizzato"])
    categorie   = len(set(d["categoria"] for d in DOCUMENTS))
    tot_pagine  = sum(d["pagine"] for d in DOCUMENTS)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("📄 Documenti totali",    totale)
    c2.metric("🤖 Indicizzati dall'AI", indicizzati)
    c3.metric("🗂️ Categorie",           categorie)
    c4.metric("📃 Pagine totali",        tot_pagine)

    st.divider()

    # ── Filtri ───────────────────────────────────────────────────────
    col_f1, col_f2, col_f3 = st.columns([2, 1, 1])

    with col_f1:
        ricerca = st.text_input("🔍 Cerca documento", placeholder="es. reclami, script, offerte...")

    with col_f2:
        tutte_cat = ["Tutte"] + sorted(set(d["categoria"] for d in DOCUMENTS))
        filtro_cat = st.selectbox("Categoria", tutte_cat)

    with col_f3:
        filtro_idx = st.selectbox("Stato indicizzazione", ["Tutti", "Indicizzati", "Non indicizzati"])

    # ── Filtraggio ───────────────────────────────────────────────────
    docs_filtrati = DOCUMENTS

    if ricerca:
        q = ricerca.lower()
        docs_filtrati = [
            d for d in docs_filtrati
            if q in d["nome"].lower()
            or q in d["descrizione"].lower()
            or any(q in tag for tag in d["tag"])
        ]

    if filtro_cat != "Tutte":
        docs_filtrati = [d for d in docs_filtrati if d["categoria"] == filtro_cat]

    if filtro_idx == "Indicizzati":
        docs_filtrati = [d for d in docs_filtrati if d["indicizzato"]]
    elif filtro_idx == "Non indicizzati":
        docs_filtrati = [d for d in docs_filtrati if not d["indicizzato"]]

    st.caption(f"Mostrati {len(docs_filtrati)} di {totale} documenti")

    st.divider()

    # ── Cards ────────────────────────────────────────────────────────
    if not docs_filtrati:
        st.warning("Nessun documento trovato con i filtri selezionati.")
        return

    for doc in docs_filtrati:
        with st.container(border=True):
            col_main, col_meta = st.columns([3, 1])

            with col_main:
                # Titolo + badge formato
                fmt_icon = FORMATO_ICON.get(doc["formato"], "📄")
                stato    = "🟢 Indicizzato" if doc["indicizzato"] else "🔴 Non indicizzato"

                st.markdown(
                    f"{fmt_icon} **{doc['nome']}** &nbsp;&nbsp;"
                    f"<span style='background:{CATEGORIA_COLOR.get(doc['categoria'], '#555')};"
                    f"color:white;padding:2px 8px;border-radius:4px;font-size:0.75rem'>"
                    f"{doc['categoria']}</span>",
                    unsafe_allow_html=True,
                )
                st.caption(doc["descrizione"])

                # Tag
                tag_str = " ".join(f"`{t}`" for t in doc["tag"])
                st.markdown(tag_str)

            with col_meta:
                st.markdown(f"**ID:** `{doc['id']}`")
                st.markdown(f"**Formato:** {doc['formato']}")
                st.markdown(f"**Pagine:** {doc['pagine']}")
                st.markdown(f"**Aggiornato:** {doc['ultima_modifica']}")
                st.markdown(stato)

    st.divider()

    # ── Tabella riassuntiva ───────────────────────────────────────────
    with st.expander("📊 Vista tabella riassuntiva"):
        df = pd.DataFrame([
            {
                "ID":           d["id"],
                "Nome":         d["nome"],
                "Categoria":    d["categoria"],
                "Formato":      d["formato"],
                "Pagine":       d["pagine"],
                "Ultima modifica": d["ultima_modifica"],
                "Indicizzato":  "✅" if d["indicizzato"] else "❌",
            }
            for d in docs_filtrati
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

    # ── Upload simulato ───────────────────────────────────────────────
    st.divider()
    st.subheader("➕ Aggiungi documento alla Knowledge Base")
    st.caption("(Funzionalità demo — l'upload non persiste)")

    with st.form("upload_form"):
        col_u1, col_u2 = st.columns(2)
        with col_u1:
            nome_doc = st.text_input("Nome documento")
            cat_doc  = st.selectbox("Categoria", ["Procedure", "Script", "Offerte", "Compliance", "FAQ", "HR", "Report"])
        with col_u2:
            file_doc = st.file_uploader("Seleziona file", type=["pdf", "docx", "xlsx", "md"])
            indicizza = st.checkbox("Indicizza subito per l'AI Agent", value=True)

        submitted = st.form_submit_button("📤 Carica documento")
        if submitted:
            if nome_doc and file_doc:
                st.success(
                    f"✅ **{nome_doc}** caricato con successo! "
                    f"{'Indicizzazione in corso...' if indicizza else 'In attesa di indicizzazione.'}"
                )
                if indicizza:
                    st.info("🤖 L'AI Agent potrà rispondere su questo documento entro pochi minuti.")
            else:
                st.error("Compila il nome e seleziona un file.")