from email import encoders
from email.header import Header
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import streamlit as st

def enviar_email_com_anexo(email_remetente, email_destinatario, senha, assunto, caminho_arquivo):
    mensagem = MIMEMultipart()
    mensagem['From'] = email_remetente
    mensagem['To'] = email_destinatario
    mensagem['Subject'] = assunto

    corpo_email = f"""Prezados,

Venho por meio deste e-mail me candidatar à vaga de {assunto}.

Atualmente, estou cursando Ciências Contábeis e busco uma oportunidade para desenvolver meus conhecimentos na área, além de contribuir com dedicação, responsabilidade e vontade de aprender.

Em anexo, encaminho meu currículo para análise.

Fico à disposição para uma possível entrevista.

Atenciosamente,
Luiz Eduardo Lima Balbino
Telefone: (28)999690335
E-mail: {email_remetente}
"""

    mensagem.attach(MIMEText(corpo_email, 'plain'))

    # ✅ ANEXO
    if caminho_arquivo is not None:
        if not caminho_arquivo.name.lower().endswith('.pdf'):
            st.error("Envie apenas arquivos PDF!")
            return

        caminho_arquivo.seek(0)
        conteudo_arquivo = caminho_arquivo.read()

        anexo = MIMEBase('application', 'pdf')
        anexo.set_payload(conteudo_arquivo)
        encoders.encode_base64(anexo)

        # 🔥 CORREÇÃO DO NOME DO ARQUIVO
        nome_arquivo = str(Header(caminho_arquivo.name, 'utf-8'))

        anexo.add_header(
            'Content-Disposition',
            'attachment',
            filename=nome_arquivo
        )

        mensagem.attach(anexo)

    try:
        servidor = smtplib.SMTP('smtp.gmail.com', 587)
        servidor.starttls()
        servidor.login(email_remetente, senha)

        servidor.send_message(mensagem)

        st.success("PDF enviado com sucesso!")

    except Exception as e:
        st.error(f"Erro ao enviar email: {e}")

    finally:
        servidor.quit()

st.title("Envio de Email com Anexo")
email_remetente = "luizeduardo071205@gmail.com"
email_destinatario = st.text_input("Digite o email do destinatário:")
assunto = st.text_input("Digite o assunto do email:")
caminho_arquivo = st.file_uploader("Selecione o arquivo a ser anexado")
senha = "dmdy xxbw vlpg fbow"

botao = st.button("Enviar Email")
if botao:
     enviar_email_com_anexo(email_remetente, email_destinatario, senha, assunto, caminho_arquivo)

