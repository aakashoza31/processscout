import sand3d as s3d

X_LEFT = -36.34
X_RIGHT = 30.2
Y_BOTTOM = -24.22
Y_TOP = 33.78
EXTRUDE_DEPTH = 25.4
FILLET_RADIUS = 10.0

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_TOP - Y_BOTTOM
Y_MID = (Y_BOTTOM + Y_TOP) / 2

profile = s3d.poly([
    (Y_BOTTOM - Y_MID, 0),
    (Y_TOP - Y_MID, 0),
    (Y_TOP - Y_MID, EXTRUDE_DEPTH),
    (Y_BOTTOM + FILLET_RADIUS - Y_MID, EXTRUDE_DEPTH),
    s3d.arc(center=(Y_BOTTOM + FILLET_RADIUS - Y_MID, EXTRUDE_DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
])
part = s3d.extrude("FilletedExtrusion", profile, WIDTH, both=True)
s3d.at(part, rx=90, rz=90)