import sand3d as s3d

WIDTH = 152.4
DEPTH = 50.8
STEP_LEFT = 25.4
STEP_RIGHT = 50.8
STEP_HEIGHT = 25.4
EXTRUSION_DEPTH = 76.2

profile = s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, DEPTH),
    (STEP_RIGHT, DEPTH),
    (STEP_RIGHT, STEP_HEIGHT),
    (STEP_LEFT, STEP_HEIGHT),
    (STEP_LEFT, DEPTH),
    (-WIDTH / 2, DEPTH),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, y=-DEPTH / 2)