import cv2
import pandas as pd

img = cv2.imread("image.jpg")

data = pd.read_csv("colors.csv")

clicked = False
r = g = b = xpos = ypos = 0

def get_color_name(R, G, B):
    minimum = 10000
    cname = ""

    for i in range(len(data)):
        d = abs(R - int(data.loc[i, "R"])) + \
            abs(G - int(data.loc[i, "G"])) + \
            abs(B - int(data.loc[i, "B"]))

        if d <= minimum:
            minimum = d
            cname = data.loc[i, "color_name"]

    return cname

def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked

    if event == cv2.EVENT_LBUTTONDBLCLK:
        clicked = True
        xpos = x
        ypos = y

        b, g, r = img[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

cv2.namedWindow("Color Detection")
cv2.setMouseCallback("Color Detection", draw_function)

while True:
    cv2.imshow("Color Detection", img)

    if clicked:
        cv2.rectangle(img, (20,20), (750,60), (b,g,r), -1)

        text = get_color_name(r,g,b) + \
               ' R=' + str(r) + \
               ' G=' + str(g) + \
               ' B=' + str(b)

        cv2.putText(img, text, (50,50), 2, 0.8,
                    (255,255,255), 2, cv2.LINE_AA)

    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()