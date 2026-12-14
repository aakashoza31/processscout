import sand3d as s3d

X_RIGHT = 19.62
X_UPPER_LEFT = -22.29
X_MID_RIGHT = 15.81
X_INNER_RIGHT = -3.24
X_LEFT = -59.12
X_LOWER_RIGHT = -10.86
X_WALL_LEFT = -55.31
Y_BOTTOM = 0.0
Y_LOWER_STEP = 3.81
Y_BASE_TOP = 35.56
Y_INNER_STEP = 39.37
Y_SLOT_BOTTOM = 43.18
Y_UPPER_STEP = 81.28
Y_TOP = 85.09
MAIN_DEPTH = 19.05
ADDED_DEPTH = 3.81
SLOT_WIDTH = 12.7
SLOT_DEPTH = 3.81

# Translate by the centre of the sketch's bounding box.
DX = -(X_RIGHT + X_LEFT) / 2
DY = -(Y_TOP + Y_BOTTOM) / 2
outline = [
    (X_RIGHT + DX, Y_BASE_TOP + DY),
    (X_RIGHT + DX, Y_TOP + DY),
    (X_UPPER_LEFT + DX, Y_TOP + DY),
    (X_UPPER_LEFT + DX, Y_UPPER_STEP + DY),
    (X_MID_RIGHT + DX, Y_UPPER_STEP + DY),
    (X_MID_RIGHT + DX, Y_SLOT_BOTTOM + DY),
    (X_INNER_RIGHT + DX, Y_SLOT_BOTTOM + DY),
    (X_INNER_RIGHT + DX, Y_INNER_STEP + DY),
    (X_LEFT + DX, Y_INNER_STEP + DY),
    (X_LEFT + DX, Y_BOTTOM + DY),
    (X_LOWER_RIGHT + DX, Y_BOTTOM + DY),
    (X_LOWER_RIGHT + DX, Y_LOWER_STEP + DY),
    (X_WALL_LEFT + DX, Y_LOWER_STEP + DY),
    (X_WALL_LEFT + DX, Y_BASE_TOP + DY),
]
part = s3d.extrude("Part", s3d.poly(outline), MAIN_DEPTH)
extension = s3d.at(s3d.extrude("Extension", s3d.rect(X_LOWER_RIGHT-X_LEFT, Y_INNER_STEP-Y_BOTTOM), ADDED_DEPTH), x=(X_LEFT+X_LOWER_RIGHT)/2+DX, y=(Y_BOTTOM+Y_INNER_STEP)/2+DY, z=MAIN_DEPTH-ADDED_DEPTH)
s3d.join(part, extension)
slot = s3d.at(s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), 2*ADDED_DEPTH), x=X_WALL_LEFT+SLOT_WIDTH/2+DX, y=Y_BASE_TOP-SLOT_DEPTH/2+DY, z=MAIN_DEPTH-ADDED_DEPTH)
s3d.cut(part, slot)