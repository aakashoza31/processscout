import sand3d as s3d

X_LEFT = -92.38
X_RIGHT = 60.02
X_SHOULDER = 9.22
Z_BOTTOM = -53.9
Z_TOP = 73.1
Z_KNEE = 22.3
OFFSET = 25.4
DEPTH = 76.2

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Z_TOP - Z_BOTTOM

profile = s3d.poly([
    (X_LEFT, Z_BOTTOM),
    (X_RIGHT, Z_BOTTOM),
    (X_RIGHT, Z_KNEE),
    (X_SHOULDER, Z_TOP),
    (X_LEFT, Z_TOP),
])
part = s3d.extrude("ExtrudedSketch", profile, DEPTH)
s3d.at(part, x=-WIDTH / 2 + (X_LEFT + X_RIGHT) / 2, z=-Z_BOTTOM, on=s3d.Frame((0, OFFSET, 0), normal=(0, -1, 0)))