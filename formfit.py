import cv2

# Initialize default camera 
cap = cv2.VideoCapture(0)

# check if camera is open
if not cap.isOpened():
    print("Error: Could not open camera.")
    raise SystemExit(1)

shape_printed = False


while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    # If frame is read correctly, ret is True
    if not ret:
        print("Error: Can't receive frame. Exiting...")
        break

    print(frame.shape)

    # Flip the frame horizontally (mirror effect)
    flipped_frame = cv2.flip(frame, 1)

    # Display the resulting frame in a window
    cv2.imshow('Camera Feed', flipped_frame)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()


