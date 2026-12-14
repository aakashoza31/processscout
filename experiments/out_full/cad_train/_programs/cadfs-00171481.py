import sand3d as s3d

X_LEFT = -153.14
X_RIGHT = 146.81
Y_HALF = 121.97
PLATE_DEPTH = 25
CORNER_RADIUS = 97.53

plate = s3d.extrude("Plate", s3d.poly([
    (X_LEFT + CORNER_RADIUS, -Y_HALF),
    (X_RIGHT, -Y_HALF),
    (X_RIGHT, Y_HALF),
    (X_LEFT, Y_HALF),
    (X_LEFT, -Y_HALF + CORNER_RADIUS),
    s3d.arc(center=(X_LEFT + CORNER_RADIUS, -Y_HALF + CORNER_RADIUS), r=CORNER_RADIUS, start=180, end=270),
]), PLATE_DEPTH)
plate = s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2)