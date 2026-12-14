import sand3d as s3d

X_A = -79.7
Y_A = -15.44
X_B = 110.8
Y_B = -15.44
X_C = 151.83
Y_C = 157.56
X_D = -127.57
Y_D = 155.79
EXTRUDE_DEPTH = 12.7
EXTRUDE_OFFSET = 25.4
SHELL_THICKNESS = 5.08
CENTER_X = (X_A + X_C) / 2
CENTER_Y = (Y_A + Y_C) / 2

outline = s3d.poly([
    (X_A - CENTER_X, Y_A - CENTER_Y),
    (X_B - CENTER_X, Y_B - CENTER_Y),
    (X_C - CENTER_X, Y_C - CENTER_Y),
    (X_D - CENTER_X, Y_D - CENTER_Y),
])
tray = s3d.extrude("ShelledExtrusion", outline, EXTRUDE_DEPTH)
tray = s3d.at(tray, z=0)
inside = s3d.offset(outline, -SHELL_THICKNESS)
s3d.pocket(tray, inside, depth=SHELL_THICKNESS, on=tray.face("top"))