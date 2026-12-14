import sand3d as s3d

X_LEFT = -44.42
X_RIGHT = 16.54
Y_BOTTOM = -81.21
Y_TOP = 43.25
THICKNESS = 10.16
CORNER_RADIUS = 5.08
RIM_RADIUS = 2.54
SLOT_X_LEFT = -41.88
SLOT_X_RIGHT = -21.98
SLOT_DEPTH = 2.032
WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_TOP - Y_BOTTOM
CENTER_X = (X_LEFT + X_RIGHT) / 2
CENTER_Y = (Y_BOTTOM + Y_TOP) / 2

def groove(body, y1, y2):
    groove_height = y1 - y2
    groove_y = (y1 + y2) / 2 - CENTER_Y
    tool = s3d.box("groove", SLOT_X_RIGHT - SLOT_X_LEFT, groove_height, SLOT_DEPTH)
    s3d.at(tool, x=(SLOT_X_LEFT + SLOT_X_RIGHT) / 2 - CENTER_X, y=groove_y, z=THICKNESS - SLOT_DEPTH)
    s3d.cut(body, tool)

body = s3d.extrude("body", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.fillet(body, RIM_RADIUS, edges="top bottom")
groove(body, 26.39, 23.95)
groove(body, 20.29, 17.85)
groove(body, 14.50, 12.06)
groove(body, 8.71, 6.27)
groove(body, 3.73, 2.21)
groove(body, 0.00, -2.42)
groove(body, -4.40, -6.81)
groove(body, -9.65, -12.06)
groove(body, -16.74, -18.98)
groove(body, -22.61, -25.05)
groove(body, -28.05, -30.45)
groove(body, -33.45, -35.86)
groove(body, -39.16, -41.57)
groove(body, -44.87, -47.28)
groove(body, -51.18, -53.59)
groove(body, -56.59, -59.00)
groove(body, -62.00, -64.41)