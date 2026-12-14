import sand3d as s3d

X_LEFT = -124.02
X_RIGHT = 135.99
Y_BOTTOM = -66.75
Y_TOP = 41.78
PLATE_THICKNESS = 25.4
BOSS_HEIGHT = 25.4

PLATE_WIDTH = X_RIGHT - X_LEFT
PLATE_HEIGHT = Y_TOP - Y_BOTTOM
PLATE_CENTER_X = (X_LEFT + X_RIGHT) / 2
PLATE_CENTER_Y = (Y_BOTTOM + Y_TOP) / 2
# Rounded to 0.01: boss sketch centres relative to plate centre, followed by radii.
BOSS_DATA = [(-74.62, -1.33, 15.61), (2.55, -3.36, 21.15), (77.21, -3.16, 18.90)]

def boss(x, y, radius):
    return s3d.at(s3d.cylinder("boss", 2 * radius, BOSS_HEIGHT), x=x, y=y, z=PLATE_THICKNESS - 0.01)

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
first = boss(*BOSS_DATA[0])
second = boss(*BOSS_DATA[1])
third = boss(*BOSS_DATA[2])
s3d.join(plate, first, second, third)