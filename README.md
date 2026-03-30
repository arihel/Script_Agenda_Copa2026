# 🏆 Copa do Mundo 2026 - Google Calendar Automator

Script em Python desenvolvido para automatizar a criação do calendário completo da **Copa do Mundo FIFA 2026** no formato `.ics` (iCalendar). O projeto cobre todos os 104 jogos do torneio, desde a abertura até a grande final.

---

## ✨ Diferenciais deste Script

* **Cobertura Total:** Todos os 104 jogos mapeados conforme a tabela oficial da FIFA.
* **Fuso Horário:** Conversão automática para o **Horário de Brasília (BRT)**.
* **Alertas:** Notificação automática no celular 30 minutos antes do apito inicial.
* **IDs Fixos (Anti-Duplicação):** UIDs consistentes que permitem atualizar a agenda (ex: após a definição de confrontos de mata-mata) sem criar eventos duplicados.
* **Visual Personalizado:** Títulos organizados com as bandeiras das seleções e ícones para fácil identificação visual na agenda.

---

## 🚀 Como Funciona

O script processa os dados de um arquivo CSV estruturado e gera um arquivo de calendário universal compatível com **Google Agenda**, **Apple Calendar** e **Outlook**.

### 📋 Pré-requisitos
1.  **Python 3.x** instalado.
2.  Arquivo `jogos_copa.csv` na mesma pasta do script.

### ⚙️ Execução
No seu terminal, dentro da pasta do projeto, execute:

```bash
python agenda_copa.py
```

Após a execução, o arquivo `CopaDoMundo2026_Oficial.ics` será criado automaticamente.

---

## 📅 Como Importar no Google Agenda

1.  Acesse o [Google Agenda](https://calendar.google.com) no seu computador.
2.  Clique no ícone de **Engrenagem (Configurações)** no canto superior direito.
3.  No menu à esquerda, vá em **Importar e Exportar**.
4.  Selecione o arquivo `.ics` gerado pelo script.
5.  Escolha a agenda de destino e clique em **Importar**.

---

## 👨‍💻 Autor

<p align="left">
  <strong>Arihel Secron</strong><br>
  <em>Motion Designer & Bacharel em Sistemas de Informação</em>
</p>

<p align="left">
  <a href="https://github.com/arihel">
    <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
  </a>
  <a href="https://linkedin.com/in/arihelsecron">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
  </a>
</p>
