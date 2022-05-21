#Web scraping
import requests
from bs4 import BeautifulSoup
import lxml

#Misc
import time

#Mailing client
import smtplib
from email import encoders, message
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart

src_code = ""
def get_source():
    global src_code
    url_news = 'https://www.ualberta.ca/news/index.html'

    r = requests.get(url=url_news)
    src_code = BeautifulSoup(r.text, 'lxml')

src_titles = []
n = 0
def filter():
    global titles, src_code, n, src_titles
    src_titles = src_code.find_all('h3')
    for title in src_titles:
        n += 1
        print(n, title.text)

def get_news():
    global titles, n, src_titles, src_code
    users_interest = int(input("\nIs there a particular news title number that interests you? 1-" + str(n) +":\n"))
    if users_interest > 0 and users_interest <= n:
        users_interest -= 1
        print("\nYou are interested in " + '"' + src_titles[users_interest].text +'"' + ".")
        #time.sleep(2)
        print("Emailing the news link to you now!")
        src_link = src_titles[users_interest].find('a')
        link = src_link.get('href')
        if link[0:28] != 'https://www.ualberta.ca/news/':
            if link[0:29] != 'https://www.ualberta.ca/folio':
                link = 'https://www.ualberta.ca/news/' + link
        with open('url.txt', 'w') as f:
            f.write(link)
        return True     #confirms if user input integer is in range
    else:
        return False

def decrypt(key):
    encrypted_pass = ""
    key = int(key)
    decrypted_pass = ""
    with open('password.txt', 'r') as f:
        encrypted_pass = f.readline()
        for letter in encrypted_pass:
            ascii_num = ord(letter)
            ascii_num -= key
            char = chr(ascii_num)
            decrypted_pass += char
    return decrypted_pass

def send_email(email_destination):
    password = decrypt(7)
    server = smtplib.SMTP('smtp.gmail.com', 587, None, 30)

    server.ehlo()
    server.starttls()

    server.login('archer09stream@gmail.com', password)

    msg = MIMEMultipart()
    msg['From'] = 'A Special Python Messenger'
    msg['To'] = email_destination
    msg['Subject'] = 'The news you asked for'

    with open('message.txt', 'r') as f:
        message = f.read()
    msg.attach(MIMEText(message, 'plain'))
    with open('url.txt','r') as f:
        url = f.read()
    msg.attach(MIMEText(url, 'plain'))

    text = msg.as_string()
    server.sendmail('archer09stream@gmail.com', email_destination, text)

    print("\n.")
    time.sleep(0.75)
    print("\n..")
    time.sleep(0.75)
    print("\n...")
    time.sleep(0.75)        
    print("\n\nEmail has been successfully sent!")

get_source()
filter()
time.sleep(1)
if get_news() == True:
    send_email('22nickideschenes@lannaist.ac.th')
else:
    print("\nNews number needs to be between 1-" + str(n))