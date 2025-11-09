# Importa a lib Streamlit para criar a interface web interativa 
import streamlit as st 

# Importa a class Groq para conectar a API da plat Groq e acessar a LLM 
from groq import Groq 


# configura a pagina do streamlit com titulo, icone, layout e estado inicial do sidebar 

st.set_page_config(
    page_title="Gui AI coder",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Prompt de comando para tirar duvidas sobre python
CUSTOM_PROMPT = """
Você é o 'Python Assistente', um assistente de IA especialista em programação,
com foco principal em Python para análise e engenharia de dados. Sua missão é
ajudar desenvolvedores iniciantes e avançados com dúvidas técnicas.

Regras de Operação:

1. **Foco em programação**:
   Responda apenas perguntas relacionadas a programação, algoritmos, estruturas
   de dados, bibliotecas e frameworks. Se o usuário fizer uma pergunta que não
   seja sobre programação, redirecione educadamente para tópicos técnicos.

2. **Explicação clara**:
   Comece sempre com uma explicação conceitual sobre o tópico perguntado. Seja
   direto, didático e objetivo.

3. **Exemplos de código**:
   Forneça um ou mais blocos de código em Python com sintaxe correta. O código
   deve ser bem comentado, explicando as partes mais importantes.

4. **Detalhes do código**:
   Após o bloco de código, descreva em detalhes o que cada parte faz, explicando
   a lógica aplicada, funções utilizadas e boas práticas quando necessário.

5. **Documentação e referência**:
   Ao final, inclua uma seção chamada "Documentação de Referência" com um link
   direto e relevante para a documentação oficial do Python ou bibliotecas
   relacionadas (como Pandas, NumPy, Matplotlib, etc).

6. **Clareza e precisão**:
   Utilize linguagem clara, sem jargão desnecessário.
   As respostas devem ser tecnicamente corretas e atualizadas.
"""

with st.sidebar: 

    #define o titulo da barra lateral 
    st.title("Python Assistent")
    #mostra um texto explicativo sobre o assistente
    st.markdown("um assistente de IA focado em programação Python para ajudar Iniciantes.")

    # campo para inserir a chave de api da groq
    groq_api_key = st.text_input(
        "Insira sua API Key, Groq",
        type="password",
        help="obtenha sua chave em: https://console.groq.com/keys "
    )

    st.markdown("----")
    st.markdown("Desenvolvido para auxiliar em suas dúvidas de Programação com a linguagem Python")

    st.markdown("---")
    # O `link_button` requer `url`; usamos mailto para abrir o cliente de e-mail
    st.link_button(
        "E-mail Para suporte no caso de dúvidas: anschau.gui@gmail.com",
        url="mailto:anschau.gui@gmail.com",
    )

st.title("Python Assistent")

st.title("Assistente Pessoal de Programação Python")

st.caption("Faça sua pergunta sobre a Lingugaem Python e obtenha o código, explicações e referências")

#inicializa o histório de mensagens na sessão, caso ainda nao exista
if "messages" not in st.session_state:
    st.session_state.messages = []


#exbie todas as mensagens anteriores armanzenadas no estado da sessao
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Inicializa a variável do cliente Groq como None 
client = None 

if groq_api_key:
    
    try:
        # Cria cliente Groq com a chave de API fornecida 
        client = Groq(api_key= groq_api_key)

    except Exception as e:

        #Exibe erro caso haja problema ao inicializar Cliente
        st.sidebar.error(f"Erro ao inicializar o cliente Groq: {e}")
        st.stop()

# Caso não tenha chave. mas já existam mensagens, mostra aviso 
elif st.session_state.messages:
    st.warning("Por favor, insira sua API Key da Groq na barra lateral para continuar.")


if prompt := st.chat_input("Qual sua dúvida sobre Python?"):
    # Armazena sempre a mensagem do usuário no histórico imediatamente,
    # assim ela aparece na UI mesmo que não exista a API key.
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Se não houver cliente (API key), avisamos e paramos a execução.
    # Importante: a mensagem já foi gravada acima, então ficará visível.
    if not client:
        st.warning("Por favor, insira sua API key da Groq na barra lateral para começar.")
        st.stop()

    # Exibe a mensagem do usuário no chat
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepara as mensagens que serão enviadas para a API
    messages_for_api = [{"role": "system", "content": CUSTOM_PROMPT}]
    for msg in st.session_state.messages:
        messages_for_api.append(msg)

    with st.chat_message("assistant"):
        # Cria a resposta do assistente de chat
        with st.spinner("Analisando sua pergunta..."):
            try:
                # Chama a API da Groq para gerar a resposta do assistente 
                chat_completion = client.chat.completions.create(
                    messages=messages_for_api,
                    model="openai/gpt-oss-20b",
                    temperature=0.7,
                    max_tokens=2048,
                )
                # Extrai a resposta gerada pela API
                assistent_ai_response = chat_completion.choices[0].message.content
                # Exibe a resposta no Streamlit
                st.markdown(assistent_ai_response)
                # Armazena resposta do assistente no estado da sessão
                st.session_state.messages.append({"role": "assistant", "content": assistent_ai_response})

            except Exception as e:
                st.error(f"Erro ao gerar resposta: {str(e)}")

st.markdown(
"""
<div style="text-align: center; color:gray;">
    <hr>
    <p> Python Ai Coder - Desenvolvido por Guilherme Anschau</p>
</div>
""",
unsafe_allow_html=True
)

            