import os
import cv2
import numpy as np
from PIL import Image
import pickle

base_dir = os.path.dirname(os.path.abspath(__file__))
image_dir = os.path.join(base_dir, "faces")

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()

current_id = 0
label_ids = {} #empty dictionary
y_labels = []
x_train = []

for root, dirs, files in os.walk(image_dir):    #finds path of existing images
    for file in files:
        if file.endswith("png") or file.endswith("jpg") or file.endswith("webp"):
            path = os.path.join(root, file)
            label = os.path.basename(os.path.dirname(path)).replace(" ", "-").lower()
            #print(label, path)
            if not label in label_ids:
                label_ids[label] = current_id
                current_id += 1
            
            id_ = label_ids[label]
            #print(label_ids) #label persons name to a number
            #y_labels.append(label) #   a number
            #x_train.append(path)   #   verify this image, turninto numpy array, grayscale
            pil_image = Image.open(path).convert("L") #turns grayscale
            image_array = np.array(pil_image,"uint8") #converts image into numbers
            #print(image_array)
            faces = face_cascade.detectMultiScale(image_array, scaleFactor=1.5, minNeighbors=5)
            
            for (x, y, w, h) in faces:
                roi = image_array[y:y+h, x:x+w]
                x_train.append(roi)
                y_labels.append(id_)
            
#print(y_labels)
#print(x_train)

with open("labels.pickle", 'wb') as f:
    pickle.dump(label_ids, f)
    
recognizer.train(x_train, np.array(y_labels)) #training data(numpy arrays)
recognizer.save("trainer.yml")
print("done")