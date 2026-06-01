# services/fake_agent.py

# La tua lista di documenti (Knowledge Base)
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
    }
]

def cerca_contesto(query: str) -> list:
    """Filtra i documenti indicizzati pertinenti alla domanda."""
    query_doc = query.lower()
    risultati = []
    for doc in DOCUMENTS:
        if doc["indicizzato"]:
            if (query_doc in doc["nome"].lower() or 
                query_doc in doc["descrizione"].lower() or 
                any(query_doc in t.lower() for t in doc["tag"])):
                risultati.append(doc)
    return risultati

def genera_soluzione_simulata(query: str, documenti: list) -> str:
    """
    Simula l'output di un LLM (es. GPT-4) che elabora una soluzione 
    specifica unendo il contesto dei documenti trovati.
    """
    query_clean = query.lower()
    
    # Caso 1: Gestione Reclami / Rimborsi
    if "reclamo" in query_clean or "rimbors" in query_clean or "escalation" in query_clean:
        doc = next((d for d in documenti if d["id"] == "DOC-004"), DOCUMENTS[3])
        return f"""
### 🛠️ Soluzione Elaborata (Rif: {doc['nome']})
In base alle linee guida aziendali sui reclami, ecco la procedura operativa da seguire subito:

1. **Classificazione:** Identifica se il reclamo è di livello *Lieve*, *Moderato* o *Critico*.
2. **Tempistiche SLA:** I reclami standard vanno lavorati entro **48 ore**.
3. **Rimborso:** Se l'utente richiede un rimborso economico:
   * Fino a 50€: approvazione diretta dell'operatore.
   * Superiore a 50€: effettua l'**Escalation** al Team Leader inviando il ticket alla coda *CC-Advanced*.
        """

    # Caso 2: Script di Vendita / Chat / Telefono
    elif "vendit" in query_clean or "script" in query_clean or "parl" in query_clean:
        return """
### 📞 Script di Supporto alla Vendita Gestione Obiezioni
Ecco la soluzione conversazionale pronta per l'uso estratta dagli Script di Vendita:

* **Obiezione dell'utente:** *"Costa troppo / Non sono sicuro"*
* **Risposta dell'Agente:** *"Capisco perfettamente la sua transizione. Le evidenzio però che l'offerta attuale del Q2 blocca il prezzo per 12 mesi senza vincoli. Vuole valutare i dettagli senza impegno?"*
* **Azione:** Se sei al telefono segui il flow decisionale fonico, se sei in chat privata mantieni frasi brevi e usa le emoji per risultare cordiale.
        """

    # Caso 3: Offerte e Prezzi
    elif "offert" in query_clean or "prezz" in query_clean or "costa" in query_clean:
        doc = next((d for d in documenti if d["id"] == "DOC-005"), DOCUMENTS[4])
        return f"""
### 💰 Riepilogo Soluzione Offerte (Rif: {doc['nome']})
Ecco il piano tariffario attivo per rispondere al cliente:

* **Target:** Nuovi clienti ed Escalation retention.
* **Canali abilitati:** Chat Privata, Telefono e Form Web.
* **Nota Operativa:** Verifica sul database se il cliente ha già ricevuto proposte commerciali nell'ultimo mese prima di applicare lo sconto Q2.
        """

    # Caso 4: Generico se trova un documento ma non rientra nei casi sopra
    elif documenti:
        doc = documenti[0]
        return f"""
### 📄 Risoluzione Guidata
Ho analizzato il documento **{doc['nome']}**. Ecco i punti chiave per risolvere la richiesta dell'utente:
* **Contesto:** {doc['descrizione']}
* **Azione consigliata:** Consulta l'ID mappa `{doc['id']}` aggiornato al {doc['ultima_modifica']} per applicare la policy corretta sul canale di riferimento.
        """
        
    # Caso 5: Nessun documento trovato nella KB
    else:
        return """
### 🤖 Generazione Soluzione Libera (Nessun documento trovato nella KB)
Non ho trovato procedure aziendali specifiche per questa domanda nella Knowledge Base, ma ecco una **soluzione standard di Customer Care** applicabile:

1. **Ascolto Attivo:** Rassicura il cliente prendendo in carico il problema (es. *"Comprendo il disagio, verifichiamo subito insieme"*).
2. **Verifica Anagrafica:** Chiedi codice cliente o email per aprire la scheda CRM.
3. **Soluzione Temporanea:** Se non puoi risolvere subito, apri un ticket interno in categoria *Supporto Tecnico* e prometti un ricontatto entro 24 ore.
        """

def ask_agent(user_input: str) -> dict:
    """Funzione principale chiamata da Streamlit."""
    
    # 1. Cerca i documenti pertinenti
    docs_pertinenti = cerca_contesto(user_input)
    
    # 2. Genera la soluzione (con o senza documenti)
    risposta_finale = genera_soluzione_simulata(user_input, docs_pertinenti)
    
    return {
        "nome": "LUO'S AI Agent",
        "email": "azienda@azienda.com",
        "azienda": "LUO DIGITAL",
        "risposta": risposta_finale
    }

#from faker import Faker

#fake = Faker("it_IT")

#def ask_agent(prompt):
    #return {
    #    "nome": fake.name(),
   #     "email": fake.email(),
  #      "azienda": fake.company(),
 #       "risposta": f"Hai chiesto: {prompt}"
#    }