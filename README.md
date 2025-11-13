# smtp-simple-email-sendler

Uma implementação simples em Python para enviar e-mails (códigos de verificação) usando SMTP.

## Visão geral

Este pequeno projeto fornece uma classe `EmailServer` (no arquivo `main.py`) que:
- Lê `EMAIL` e `PASSWORD_APP` de variáveis de ambiente (via `python-dotenv`).
- Gera um código numérico de verificação aleatório.
- Monta uma mensagem `MIMEText` e envia via SMTP (Gmail por padrão).

É ideal como exemplo ou ponto de partida para sistemas que precisam enviar códigos de verificação por e-mail.

## Recursos

- Classe orientada a objetos (`EmailServer`).
- Uso de variáveis de ambiente para credenciais sensíveis.
- Envio via `smtplib` com `starttls()` para segurança.
- Proteção básica via `properties` que impedem reatribuição direta de campos sensíveis.

## Arquivos principais

- `main.py` — implementação da classe e exemplo de envio.
- `README.md` — (este arquivo) visão geral e instruções.

## Requisitos

- Python 3.8+
- Dependências (instalar via pip):

```bash
pip install python-dotenv
```

> Observação: o código usa apenas a biblioteca padrão do Python além de `python-dotenv`.

## Variáveis de ambiente

Coloque no arquivo `.env` na raiz do projeto:

```
EMAIL=seu_email@gmail.com
PASSWORD_APP=sua_senha_de_aplicativo
```

- `EMAIL`: endereço que será usado como remetente.
- `PASSWORD_APP`: senha de aplicativo (recomendado para Gmail — não sua senha principal). 

## Como usar

1. Instale dependências:

```bash
pip install python-dotenv
```

2. Crie um arquivo `.env` com as variáveis mencionadas.

3. Execute o script (exemplo simples em `main.py`):

```bash
python main.py
```

O script atualmente chama `email.send_verification_code("destinatario@exemplo.com")` no final, que gera um código e envia a mensagem.

## Segurança e boas práticas

- Use senhas de aplicativo (App Passwords) em provedores como Gmail em vez da senha principal.
- Sempre valide certificados TLS ao usar conexões seguras. No Python, prefira criar um contexto SSL seguro: