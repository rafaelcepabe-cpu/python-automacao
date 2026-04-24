# 📧 Automação de Envio de E-mails com PyAutoGUI

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com/?color=00C2FF&size=25&center=true&vCenter=true&width=600&lines=Automação+com+Python;Envio+automático+de+e-mails;Produtividade+e+eficiência" />
</p>

---

## 🚀 Sobre o Projeto

Este projeto automatiza o envio de e-mails utilizando **Python** e **PyAutoGUI**, simulando ações humanas como cliques, digitação e navegação na interface.

💡 Ideal para tarefas repetitivas, como envio de relatórios ou notificações.

---

## 🛠️ Tecnologias

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/PyAutoGUI-00C2FF?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Automation-FF6F00?style=for-the-badge"/>
</p>

---

## ⚙️ Funcionalidades

✅ Abertura automática do navegador ou app de e-mail
✅ Preenchimento automático de destinatário
✅ Inserção de assunto e mensagem
✅ Envio automático de e-mails
✅ Simulação de mouse e teclado

---

## 🧠 Como Funciona

```python
import pyautogui
import time

time.sleep(5)  # tempo para abrir o navegador

pyautogui.click(x=500, y=300)  # exemplo de clique
pyautogui.write("email@exemplo.com")
pyautogui.press("tab")
pyautogui.write("Assunto automático")
pyautogui.press("tab")
pyautogui.write("Mensagem enviada automaticamente")
pyautogui.press("enter")
```

📌 O script utiliza coordenadas da tela para interagir com os elementos.

---

## 📌 Aplicações

* 📊 Envio de relatórios automáticos
* 📩 Comunicação em massa
* 🏢 Processos administrativos
* 🤖 Automação de tarefas repetitivas

---

## ⚠️ Atenção

⚠️ A automação depende da resolução da tela
⚠️ Mudanças na interface podem quebrar o script
⚠️ Use `time.sleep()` para garantir sincronização

---

## 📈 Melhorias Futuras

* 📂 Integração com Excel/CSV
* 🧾 Personalização de e-mails
* 🔒 Tratamento de erros
* 📧 Uso de SMTP (mais profissional)

---

## 🏆 Aprendizados

✔️ Automação com Python
✔️ Interação com interface gráfica
✔️ Organização de scripts
✔️ Otimização de tarefas

---
---
<p align="center">
  ⭐ Se esse projeto te ajudou, considere dar um star!
</p>
