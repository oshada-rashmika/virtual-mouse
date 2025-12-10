# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 20:22:15 2025

@author: Oshada Rashmika Rodrigo
"""

import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math

# --- OPTIMIZATION 1: REMOVE LATENCY ---
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False # Be careful! Move mouse to corner won't kill script now.
# --------------------------------------

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, 
                       min_detection_confidence=0.7, # Higher confidence reduces false detections
                       min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

screen_width, screen_height = pyautogui.size()
frame_reduction = 100

# Smoothening variables
smoothening = 7  # Increased from 5 to 7 for softer movement
plocX, plocY = 0, 0
clocX, clocY = 0, 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, _ = img.shape
    
    # Draw the boundary box
    cv2.rectangle(img, (frame_reduction, frame_reduction), 
                  (w - frame_reduction, h - frame_reduction), (0, 255, 0), 2)
    
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            lmList = []
            for id, lm in enumerate(hand_landmarks.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])
            
            if len(lmList) != 0:
                x1, y1 = lmList[8][1], lmList[8][2]  # Index Tip
                x2, y2 = lmList[4][1], lmList[4][2]  # Thumb Tip
                
                # Check for Click (Pinch)
                # We calculate this FIRST to decide if we should freeze the mouse
                distance = math.hypot(x2 - x1, y2 - y1)
                is_clicking = distance < 40
                
                # --- OPTIMIZATION 3: CLICK STABILIZATION ---
                # Only move the mouse if we are NOT clicking
                if not is_clicking:
                    # Convert Coordinates
                    x3 = np.interp(x1, (frame_reduction, w - frame_reduction), (0, screen_width))
                    y3 = np.interp(y1, (frame_reduction, h - frame_reduction), (0, screen_height))
                    
                    # Smooth Values
                    clocX = plocX + (x3 - plocX) / smoothening
                    clocY = plocY + (y3 - plocY) / smoothening
                    
                    # --- OPTIMIZATION 2: DEAD ZONE ---
                    # Only move if the change is significant (> 2 pixels)
                    # This prevents "micro-jitter" when hand is still
                    if abs(clocX - plocX) > 2 or abs(clocY - plocY) > 2:
                        pyautogui.moveTo(clocX, clocY)
                        plocX, plocY = clocX, clocY
                # -------------------------------------------
                
                # Handle Click Action
                if is_clicking:
                    cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)
                    pyautogui.click()
                    # Optional: Add a small delay to prevent double-clicking too fast
                    # cv2.waitKey(100) 

            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # Calculate and Display FPS (Frames Per Second)
    # This helps you see if your computer is lagging
    # (Optional implementation usually requires a time variable, 
    # but for now, just seeing the feed is enough)

    cv2.imshow("Virtual Mouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()