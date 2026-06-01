import streamlit as st
from services.fake_agent import ask_agent

def show_agentai():
    st.title("AI Assistant")
    st.caption("Interroga l'AI Agent aziendale connesso alla Knowledge Base.")

    # Creo l'input di testo per l'utente
    user_input = st.text_input(
        "Come posso aiutarti oggi?",
        placeholder="es. Come gestisco un reclamo?"
    )
    
    if st.button("Invia domanda"):
        if user_input.strip() != "":
            with st.spinner("L'AI sta analizzando i documenti..."):
                # Richiamo la funzione modificata sopra
                result = ask_agent(user_input)

            st.divider()
            st.subheader("🤖 Risposta dell'Agent")
            
            # Mostro i metadati dell'Agent
            col1, col2, col3 = st.columns(3)
            col1.markdown(f"**👤 Operatore:** {result['nome']}")
            col2.markdown(f"**📧 Supporto:** {result['email']}")
            col3.markdown(f"**🏢 Sistema:** {result['azienda']}")
            
            st.info(result['risposta'])
        else:
            st.warning("Per favore, inserisci una domanda prima di premere Invia.")

#import streamlit as st
#from services.fake_agent import ask_agent


#def show_agentai():

    

 #   st.title("AI Assistant")
    #creo imput di testo per l'utente
  #  user_input = st.text_input(
        "Fai una domanda",
        placeholder="Scrivi qui..."
 #   )
    

  #  if st.button("Invia"):
        #creo
   #     result = ask_agent(user_input)

    #    st.write("### Risposta")

     #   st.write(f"👤 Nome: {result['nome']}")
       # st.write(f"📧 Email: {result['email']}")
      #  st.write(f"🏢 Azienda: {result['azienda']}")
        #st.write(result['risposta'])

      


 #from openai import OpenAI




#from dotenv import load_dotenv
#import os

# carico la variabile d'ambiente
#load_dotenv()

# utilizzo di una key per l'agente
#client = OpenAI(
#    api_key=os.getenv("OPENAI_API_KEY")
#)




#if st.button("Invia"):
# creo la condizione in cui il campo non debba mai essere vuoto - utilizzo la funzione strip() perchè rimuovo gli spazi nella stringa per non ricevere l'errore dell'else appena atterro sulla pagina
#   if not user_question.strip():
#      st.warning("Inserisci una domanda.")
#
#       # creazione del prompt dando il ruolo e la conoscenza al nostro agente solo ed esclusivamente della nostra documentazione interna
#      prompt = f"""
#     Sei un assistente AI interno per customer care.
#
#       Usa esclusivamente le informazioni presenti
#      nella knowledge base.
#
#       KNOWLEDGE BASE:
#      {knowledge_base}
#
#       DOMANDA:
#      {user_question}
#
        # inviamo la richiesta del prompt al server (scrivo due parti di codice, una commentata poichè funzionante ma richiede token a pagamento, quindi useremo delle "fake answer")
        #response = client.chat.completions.create(
        #    model="gpt-4o-mini",
        #    messages=[
        #        {
        #            "role": "system",
        #            "content": "Sei un AI Assistant interno."
        #        },
        #        {
        #            "role": "user",
        #            "content": prompt
        #        }
        #    ]
        #)

# Output UI
#st.success(answer)


        # estrazione del testo generato dal nostro agente
        #answer = response.choices[0].message.content

        # visualizzazione del testo da parte dell'operatore/consulente
        #st.success(answer)
        #quindi l'operatore se non scrive nulla e clicca invia, apparirà un testo di blocco
        #else:
        #    st.warning("Inserisci una domanda.")
       