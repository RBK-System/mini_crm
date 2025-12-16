## 📌 Mini CRM Desktop com Automação (Python + Tkinter + n8n)

Mini CRM desktop desenvolvido em **Python**, com interface moderna usando **CustomTkinter**, banco de dados **SQLite** e **automações integradas via n8n**.

O sistema foi pensado para **pequenos negócios**, permitindo gerenciar clientes, registrar contatos e automatizar comunicações como e-mail (e futuramente WhatsApp).

---

## 🚀 Funcionalidades

✔ Cadastro, edição e exclusão de clientes  
✔ Interface moderna em **cards (estilo SaaS)**  
✔ Busca e seleção visual de clientes  
✔ Envio de contato automático via **n8n**  
✔ Registro de **histórico de contatos** por cliente  
✔ Visualização de histórico em janela dedicada  
✔ Exportação de clientes para **CSV**  
✔ Banco de dados local (SQLite)  
✔ UX com feedbacks e confirmações

---

## 🖥️ Tecnologias Utilizadas

- **Python 3**  
- **CustomTkinter** (interface moderna)  
- **Tkinter** (messagebox nativo)  
- **SQLite**  
- **n8n** (automação e integrações)  
- **Requests**  
- **CSV**

---

## 🧩 Arquitetura do Projeto

```
mini_crm/
│
├── app.py
├── database/
│   └── db.py
│
├── services/
│   ├── n8n_service.py
│   ├── contact_history_service.py
│   └── export_service.py
│
├── ui/
│   ├── main_window.py
│   ├── client_form.py
│   ├── client_card.py
│   ├── client_cards_view.py
│   └── contact_history_window.py
│
└── README.md
```

---

## 🔁 Integração com n8n

O sistema se integra com **n8n via Webhook**, permitindo automações como:

- Envio automático de e-mails
- Disparo de mensagens após X dias
- Integração com Google Sheets ou outros serviços

### Exemplo de payload enviado ao n8n:

```json
{
  "name": "João Silva",
  "phone": "(11) 99999-9999",
  "email": "joao@email.com"
}
```

---

## 🗃️ Banco de Dados

### Tabela `clients`
- id
- name
- phone
- email
- notes
- created_at

### Tabela `contact_history`
- id
- client_id
- type
- message
- created_at

---

## 📤 Exportação CSV

O sistema permite exportar todos os clientes para um arquivo CSV contendo:

- Dados do cliente
- Data de criação
- Data do último contato registrado

Compatível com **Excel** e **Google Sheets**.

---

## 🛠️ Como executar o projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/RBK-System/mini-crm.git
cd mini-crm
```

### 2️⃣ Criar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Instalar dependências

```bash
pip install customtkinter requests
```

### 4️⃣ Executar

```bash
python app.py
```

---

## 📸 Screenshots

> Adicione imagens da interface aqui (cards, histórico, exportação CSV).

---

## 🎯 Objetivo do Projeto

Este projeto foi desenvolvido com foco em:

- Praticar **CRUD**
- Trabalhar com **UI desktop moderna**
- Integrar **automação com n8n**
- Aplicar boas práticas de organização e UX
- Criar um projeto **realista e útil** para portfólio

---

## 🔮 Possíveis melhorias futuras

- WhatsApp automático
- Dashboard com métricas
- Status de clientes (Lead / Cliente)
- Autenticação
- Geração de executável (.exe)
- Tema claro / escuro

---

## 👨‍💻 Autor

Desenvolvido por **Ranyeri Korczel**  
📧 Contato: rk.dev.system@gmail.com  
🔗 GitHub: https://github.com/RBK-System
