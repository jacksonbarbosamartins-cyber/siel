import streamlit as st
import pandas as pd

st.set_page_config(page_title="Gerador de Mensagens WhatsApp", page_icon="💬", layout="centered")

st.title("💬 Gerador Automático de Mensagens - Reativação de Clientes")

st.markdown("""
Envie uma planilha com as colunas:
- **nome**
- **dias_inativo** (ex: 90, 120, 150)
- **descricao** (opcional)
""")

uploaded_file = st.file_uploader("📂 Envie o arquivo Excel ou CSV", type=["xlsx", "csv"])

def gerar_mensagem(nome, dias, descricao):
    descricao_txt = f" sobre {descricao}" if pd.notna(descricao) and str(descricao).strip() != "" else ""

    try:
        dias = int(dias)
    except:
        dias = 0

    if dias <= 90 and dias > 0:
        return (f"Oi, {nome}! 👋 Faz um tempinho que a gente não se fala 😅 "
                f"Chegaram umas novidades{descricao_txt} que estão incríveis 😍 "
                "Quer que eu te mostre rapidinho?")

    elif dias <= 120 and dias > 90:
        return (f"Ei, {nome}! Tudo bem? ☀️ "
                "Tô fazendo um quiz rápido pra saber o que mais combina contigo 😄 "
                "Quer participar e ver novidades?")

    elif dias >= 150:
        return (f"{nome}, tudo bem? 💛 "
                f"Vi que faz um tempinho que não conversamos{descricao_txt}. "
                "Se quiser retomar o papo, estou por aqui 😉")

    else:
        return f"Oi, {nome}! 😊 Tudo certo por aí?"

if uploaded_file:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        required = {"nome", "dias_inativo", "descricao"}
        if required.issubset(set(df.columns)):
            df["mensagem"] = df.apply(lambda x: gerar_mensagem(x["nome"], x["dias_inativo"], x["descricao"]), axis=1)
            st.success("✅ Mensagens geradas com sucesso!")

            for idx, row in df.iterrows():
                with st.expander(f"💬 {row['nome']} ({row['dias_inativo']} dias)"):
                    st.write(row["mensagem"])
                    # show code block for easier copy
                    st.code(row["mensagem"])
                    # Copy button: store the message in session state so user can copy manually
                    key = f"msg_copy_{idx}"
                    if st.button(f"📋 Copiar mensagem de {row['nome']}", key=key):
                        st.session_state[key] = row["mensagem"]
                        st.success("Mensagem copiada para o estado da sessão. Agora pressione Ctrl+C no campo abaixo para copiar.")
                    st.text_area("Mensagem (selecionar e copiar):", value=row["mensagem"], height=120)

            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Baixar todas em CSV", csv, "mensagens_geradas.csv", "text/csv")
        else:
            st.error("⚠️ A planilha precisa ter as colunas: nome, dias_inativo e descricao.")
    except Exception as e:
        st.error(f"Erro ao processar arquivo: {e}")

st.markdown("---")
st.caption("💡 Dica: copie e envie direto pelo WhatsApp Web com um toque humano 😉")
