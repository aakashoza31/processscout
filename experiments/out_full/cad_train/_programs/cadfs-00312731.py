import sand3d as s3d

X_LEFT = -57.17
X_RIGHT = 20.29
X_STEP = -4.97
Y_BOTTOM = -35.18
Y_STEP = 3.69
Y_TOP = 17.31
X_EXTENSION_RIGHT = -17.87
Y_EXTENSION_TOP = -8.94
DEPTH = 25.4

# Main outline vertices are the source sketch coordinates, before centering the full bounding box.
main_body = s3d.extrude("MainBody", s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_STEP),
    (X_STEP, Y_STEP),
    (X_STEP, Y_TOP),
    (X_LEFT, Y_TOP),
]), DEPTH)
main_body = s3d.at(main_body, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)
extension_body = s3d.extrude("Extension", s3d.rect(X_EXTENSION_RIGHT - X_LEFT, Y_EXTENSION_TOP - Y_BOTTOM), DEPTH)
extension_body = s3d.at(extension_body, x=(X_LEFT + X_EXTENSION_RIGHT) / 2 - (X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_EXTENSION_TOP) / 2 - (Y_BOTTOM + Y_TOP) / 2, z=DEPTH)
s3d.join(main_body, extension_body)