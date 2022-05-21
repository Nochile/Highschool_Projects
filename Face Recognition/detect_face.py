#DO A COUNTER instead of timer for recognising and saying hello
import cv2
import numpy as np
import pickle
from gtts import gTTS
from pygame import mixer
import random as r
from datetime import datetime

#play sounds
mixer.init()

#Face recognition
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

with open("labels.pickle", 'rb') as f:
    original_labels = pickle.load(f)
    labels = {v:k for k,v in original_labels.items()} #inverting from Name:number to number:name

counter = []
for i in range(len(labels)):
    counter.append(0)

cap = cv2.VideoCapture(0)
face_cascade.load('haarcascade_frontalface_default.xml')
font = cv2.FONT_HERSHEY_SIMPLEX

#Text to speech
language = 'en'
greeted = False
beginning_lines = ["Hello", "Good morning", "Salutations", "Hey there"]

#Capture video and detect face
while True:    
    _, img = cap.read() #'_' flag used to indicate if frame read correctly, 'img' frame itself 
    
    #only recognizes in gray scale
    #Process images in BGR not RGB
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #Parameteres explained detectMultiScale(conv grayscale, Scalefactor, minNeighbors)
    face = face_cascade.detectMultiScale(gray, 1.1, 4)

    #Show face recognised
    for (x, y, w, h) in face:
        cv2.rectangle(img, (x,y), (x+w, y+h), (255, 0, 0), 2)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = img[y:y+h, x:x+w]
        
        #recognizer to predict according to yml
        id_, conf = recognizer.predict(roi_gray)
        if conf >= 55 and conf <= 100:
            #Put label into the window
            cv2.putText(img, labels[id_], (x, y+h), font, 1, (255, 255, 255), 2) #add text on frame
            
            counter[id_] += 1
            #If counter reach certain value, greet them text2speech
            if counter[id_] >= 40:
                if greeted == False:
                    greeting_text = beginning_lines[r.randint(0, (len(beginning_lines) - 1))] + labels[id_]
                    myobj = gTTS(text = greeting_text, lang = language, slow = False)
                    myobj.save("hello.mp3")
                    mixer.music.load("hello.mp3")
                    mixer.music.play()
                    greeted = True    
    
    cv2.imshow('img', img)
    k = cv2.waitKey(30) & 0xff
    if k == 27:  #break if esc key is pressed
        break

cap.release()