import sand3d as s3d

HALF_WIDTH = 50.8
HALF_HEIGHT = 50.8
ARCH_RADIUS = 25.4
STEP_X = 12.7
STEP_Y = 38.1
EXTRUSION_DEPTH = 76.2
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([
    (-HALF_WIDTH, 0),
    s3d.arc(center=(0, 0), r=ARCH_RADIUS, start=180, end=0),
    (HALF_WIDTH, 0),
    (HALF_WIDTH, HALF_HEIGHT),
    (STEP_X, HALF_HEIGHT),
    (STEP_X, STEP_Y),
    (0, STEP_Y),
    (-STEP_X, STEP_Y),
    (-STEP_X, HALF_HEIGHT),
    (-HALF_WIDTH, HALF_HEIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, z=0)