import cv2
import pickle
# rectangle for the value
width, height = 107, 48

# storing the image in pickle object, it keeps old one
try:
    with open('CarParkPos', 'rb') as f:
        posList = pickle.load(f)
except:
    posList = []


def mouseClick(events, x, y, flags, params):
    if events == cv2.EVENT_LBUTTONDOWN:
        # append the  x, y position
        posList.append((x, y))
    if events == cv2.EVENT_RBUTTONDOWN:
        # it checked if a rec have between the two rec , so it pop out
        # the enumerate () method adds a counter to an iterable and returns it in the form of an enumerating object.
        # This enumerated object can then be used directly for loops or converted into a list of tuples using the list() function.
        for i, pos in enumerate(posList):
            x1, y1 = pos
            if x1 < x < x1 + width and y1 < y < y1 + height:
                posList.pop(i)
    # wb read and write operation , dump the position list
    with open('CarParkPos', 'wb') as f:
        pickle.dump(posList, f)


while True:
    # this is for read our img
    img = cv2.imread('carParkImg.png')
    # this is the position of the rectangle
    # purple color (2) thickness
    for pos in posList:
        cv2.rectangle(img, pos, (pos[0] + width, pos[1] + height), (255, 0, 255), 2)

    cv2.imshow("Image", img)
    # function call mouseclick happen
    cv2.setMouseCallback("Image", mouseClick)
    cv2.waitKey(1)