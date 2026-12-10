import os

import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Réponds en français, de façon concise.")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    try:
        with st.spinner("Réflexion..."):
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": [{"role": "system", "content": SYSTEM_PROMPT}]
                    + st.session_state.msgs,
                    "stream": False,
                },
                timeout=300,
            )
        r.raise_for_status()
        answer = r.json()["message"]["content"]
    except requests.ConnectionError:
        st.session_state.msgs.pop()
        st.error("Ollama est injoignable. Lancez : docker compose start ollama")
        st.stop()
    except requests.HTTPError:
        st.session_state.msgs.pop()
        if r.status_code == 404:
            st.error(
                f"Modèle absent. Lancez : docker compose exec ollama ollama pull {MODEL}"
            )
        else:
            st.error(f"Erreur Ollama (code {r.status_code}).")
        st.stop()
    except requests.Timeout:
        st.session_state.msgs.pop()
        st.error("Délai dépassé. Réessayez.")
        st.stop()

    st.session_state.msgs.append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)
