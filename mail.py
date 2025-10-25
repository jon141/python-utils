import smtplib
from email.message import EmailMessage
import mimetypes
import socket
import time
import os
from typing import Union, List

class EmailSender:
    def __init__(self, fromMail: str, passwort: str, smtp_server: str, smtp_port: int):
        self.fromMail = fromMail
        self.passwort = passwort
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port

        self.message = ""
        self.subject = ""
        self.bcc = False
        self.toMail: Union[str, List[str]] = ""
        self.attachments = []

    def set_send_config(self,  message: str, subject: str, bbc: bool,  toMail: Union[str, List[str]], attachments: list = None):
        self.message = message
        self.subject = subject
        self.attachments = attachments or []
        self.bcc = bbc
        self.toMail = toMail

    def set_message(self, message: str): self.message = message
    def set_subject(self, subject: str): self.subject = subject
    def set_to_mail(self, toMail: Union[str, List[str]]): self.toMail = toMail    
    def set_from_mail(self, fromMail: str): self.fromMail = fromMail
    def set_passwort(self, passwort: str): self.passwort = passwort
    def set_smtp_server(self, smtp_server: str): self.smtp_server = smtp_server
    def set_port(self, port: int): self.smtp_port = port


    def add_attachment(self, filepath: str):
        if os.path.exists(filepath):
            self.attachments.append(filepath)
        else:
            print(f"⚠️ Datei nicht gefunden: {filepath}")

    def wait_for_internet(self, host="8.8.8.8", port=53, timeout=3):
        while True:
            try:
                socket.setdefaulttimeout(timeout)
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    sock.connect((host, port))
                print("✅ Internetverbindung verfügbar.")
                break
            except socket.error:
                print("❌ Keine Internetverbindung. Neuer Versuch in 5 Sekunden...")
                time.sleep(5)


    def send(self, message=None, subject=None, attachments=None, toMail=None, bcc=None):
        message = message or self.message
        subject = subject or self.subject
        attachments = attachments or self.attachments
        toMail = toMail or self.toMail
        bcc = self.bcc if bcc is None else bcc

        # Empfänger-Logik
        if isinstance(toMail, str):
            recipients = [toMail]
        elif isinstance(toMail, list):
            recipients = toMail
        else:
            print("❌ Ungültiger Empfänger-Typ (erwartet str oder list[str])")
            return False

        if bcc:
            recipients.append(self.fromMail)

        msg = EmailMessage()
        msg["From"] = self.fromMail
        msg["To"] = ", ".join(recipients)  # wird in der Mail lesbar angezeigt
        msg["Subject"] = subject
        msg.set_content(message)

        # Anhänge hinzufügen
        for file_path in attachments:
            mime_type, _ = mimetypes.guess_type(file_path)
            maintype, subtype = (mime_type or "application/octet-stream").split("/")
            with open(file_path, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=os.path.basename(file_path)
                )

        try:
            self.wait_for_internet()
            if self.smtp_port == 465:
                with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port) as smtp:
                    smtp.login(self.fromMail, self.passwort)
                    smtp.send_message(msg, to_addrs=recipients)
            elif self.smtp_port == 587:
                with smtplib.SMTP(self.smtp_server, self.smtp_port) as smtp:
                    smtp.starttls()
                    smtp.login(self.fromMail, self.passwort)
                    smtp.send_message(msg, to_addrs=recipients)
            else:
                print(f"⚠️ Unbekannter Port: {self.smtp_port}")
                return False

            print(f"✅ Mail erfolgreich an {', '.join(recipients)} gesendet.")
            return True

        except Exception as e:
            print(f"❌ Fehler beim Senden: {e}")
            return False
