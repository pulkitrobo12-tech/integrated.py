pip install opencv-python 

import cv2
import streamlit as st
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    cv2.imshow("Camera", frame)

    if cv2.waitkey(1)==32:
        
      cv2.imwrite('my photo',frame)
