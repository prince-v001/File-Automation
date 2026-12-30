import imaplib as imap
import os
import email
from dotenv import load_dotenv
load_dotenv()
mail = imap.IMAP4_SSL("imap.gmail.com" , 993)
Email = os.getenv("Email_Address")
password = os.getenv("Email_Password")
mail.login(Email,password)
status , _ = mail.select('inbox')

# _ , data = mail.search(None , 'ALL')
# mail_ids = data[0].split()
# latest_mails = mail_ids[-5:]

# for mail_id in latest_mails:
#     _  , data = mail.fetch(mail_id , '(RFC822)')
#     raw_mail = data[0][1]
#     msg = email.message_from_bytes(raw_mail)
#     print(f"From: {msg['from']}")
#     print("="*40)

# _ , data = mail.search(None , '(UNSEEN SUBJECT "Google")')
# for mail_id in data[0].split():
#     mail.copy(mail_id , "Invoices")
#     mail.store(mail_id , '+FLAGS' , 'SEEN')

# _ , data = mail.search(None , '(SEEN SUBJECT "Google")')
# for mail_id in data[0].split():
#     mail.store(mail_id , '-FLAGS' , '\\SEEN')

_  , data = mail.search(None , '(UNSEEN SUBJECT "Youtube")')
# print(data)
mail_id = b'182'
mail.store(mail_id , '+FLAGS' , '\\DELETED')
print("Done")





