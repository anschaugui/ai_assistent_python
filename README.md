# Python Assistent

Este projeto é um assistente em Python orientado a responder dúvidas de programação (foco em Python) usando uma interface criada com Streamlit.

O arquivo principal é `assistent_python.py`.

Resumo rápido

- Propósito: oferecer respostas com código e explicações sobre Python.
- Interface: web simples feita com Streamlit.
- Possíveis dependências: `streamlit` e `groq` (se for usar a integração com a API Groq).

Requisitos

- Python 3.10+ (ou o mesmo usado no ambiente virtual do projeto).
- Acesso à internet para instalar pacotes.

Configuração (Windows - PowerShell)

1. Abra um PowerShell na pasta do projeto:

```powershell
cd C:\Users\guian\Desktop\AIassistent
```

2. Crie e ative um ambiente virtual (se ainda não existir):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Instale dependências:

- Se `requirements.txt` estiver preenchido, rode:

```powershell
python -m pip install -r .\requirements.txt
```

- Se `requirements.txt` estiver vazio, instale manualmente as libs usadas pelo projeto:

```powershell
python -m pip install streamlit groq
```

Como executar a aplicação

Use o comando do Streamlit para executar a interface web (recomendado):

```powershell
streamlit run assistent_python.py
```

Isso abrirá a interface do assistente no navegador. Evite executar o script diretamente com `python assistent_python.py` porque o Streamlit pode emitir avisos e não habilitar o contexto de execução correto para estado da sessão.

Notas e solução de problemas comuns

- Avisos do Streamlit:
  - Mensagens como "missing ScriptRunContext" acontecem quando o script é executado com `python <arquivo>`; rode com `streamlit run` para evitar.

- Erro `TypeError: ButtonMixin.link_button() missing 1 required positional argument: 'url'`:
  - O método `st.link_button` exige o parâmetro `url`. No arquivo `assistent_python.py`, a chamada deve ser algo como:

```python
st.link_button(
    "E-mail Para suporte no caso de dúvidas: anschau.gui@gmail.com",
    url="mailto:anschau.gui@gmail.com",
)
```

- `requirements.txt` vazio:
  - Se `requirements.txt` estiver vazio, preencha com as libs do projeto (ex.: `streamlit\ngroq`) ou instale manualmente com `pip install`.

- Se a instalação falhar, verifique:
  - Se o ambiente virtual está ativado.
  - Conexão com a internet e permissões do pip.
  - Mensagens de erro no terminal (copie/cole aqui se precisar de ajuda).

Sugestões rápidas

- Atualize `requirements.txt` com as dependências exatas após instalar: `pip freeze > requirements.txt` (execute dentro do venv).
- Teste a importação das libs no Python REPL para confirmar que tudo está instalado:

```powershell
python -c "import streamlit, groq; print('ok')"
```

Se quiser, eu posso:

- Reescrever `requirements.txt` com `streamlit` e `groq`.
- Corrigir automaticamente a chamada `st.link_button` em `assistent_python.py` (se você quiser que eu aplique a mudança).
- Rodar os comandos de instalação no seu venv e reportar a saída.

Diga qual passo você prefere que eu execute agora.
