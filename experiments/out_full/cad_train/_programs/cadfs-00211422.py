import sand3d as s3d

HEIGHT = 50.8
NOTCH_HEIGHT = 25.4
LOWER_HEIGHT = 21.59
X_FIRST_STEP = 25.4
X_SECOND_STEP = 44.45
X_THIRD_STEP = 63.5
X_END = 88.9
EXTRUSION_DEPTH = 12.7

profile = s3d.poly([
    (-X_END / 2, -HEIGHT / 2),
    (-X_END / 2, HEIGHT / 2),
    (-X_END / 2 + X_FIRST_STEP, HEIGHT / 2),
    (-X_END / 2 + X_FIRST_STEP, -HEIGHT / 2 + NOTCH_HEIGHT),
    (-X_END / 2 + X_SECOND_STEP, -HEIGHT / 2 + NOTCH_HEIGHT),
    (-X_END / 2 + X_SECOND_STEP, HEIGHT / 2),
    (-X_END / 2 + X_THIRD_STEP, HEIGHT / 2),
    (-X_END / 2 + X_THIRD_STEP, -HEIGHT / 2 + LOWER_HEIGHT),
    (X_END / 2, -HEIGHT / 2 + LOWER_HEIGHT),
    (X_END / 2, -HEIGHT / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.transform(part, x=0, y=HEIGHT / 2)