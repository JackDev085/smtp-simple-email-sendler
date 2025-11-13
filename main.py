import smtplib
from email.mime.text import MIMEText
import os
import dotenv
import random

dotenv.load_dotenv()

class EmailServer:
    def __init__(self):
        self.email = None
        self.password_app = None
        self.msg_pattern = None
        self.subject = None
        
    @property
    def email(self):
        return self.__email
    
    @email.setter
    def email(self, value):
        if value == None:
            self.__email = os.getenv("EMAIL")
        else:
            raise Exception("Não pode ser setado outro email 'from'!")
        
    @property
    def password_app(self):
        return self.__password_app
    
    @password_app.setter
    def password_app(self, value):
        if value == None:
            self.__password_app = os.getenv("PASSWORD_APP")
        else:
            raise Exception("Não pode ser setado outro password_app!")
        
    @property
    def subject(self):
        return self.__subject
    
    @subject.setter
    def subject(self, value):
        if value == None:
            self.__subject = "Envio de código para login no app"
        else:
            raise Exception("Não pode ser setado outro subject!")
        
    @property
    def msg_pattern(self):
        return self.__msg_pattern
    
    @msg_pattern.setter
    def msg_pattern(self, value):
        if value == None:
            self.__msg_pattern = "O código de verificação é: "
        else:
            raise Exception("Não pode ser setado outro msg_pattern!")

    def send_verification_code(self,to):
        code_to_verify = random.randint(10000, 99999)
        msg_to_send = MIMEText(f"{self.msg_pattern}{code_to_verify}")
        msg_to_send["Subject"] = self.subject
        msg_to_send["From"] = self.email
        msg_to_send["To"] = to
        return self.send_email(msg_to_send)
    
    def send_email(self,msg_to_send):
        try:
            if isinstance(msg_to_send, MIMEText):
                with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
                    smtp.starttls()
                    smtp.login(self.email, self.password_app)
                    smtp.send_message(msg_to_send)
                    print("✅ E-mail enviado com sucesso!")
                    return True
            else:
                raise Exception("A mensagem deve ser do tipo MIMEText")
        except Exception as e:
            raise Exception(f"Erro ao enviar O email: {e}")