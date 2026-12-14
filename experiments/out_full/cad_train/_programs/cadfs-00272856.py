import sand3d as s3d

STEP = 25.4
WIDTH = 3 * STEP
HEIGHT = 2 * STEP
UPPER_HEIGHT = 3 * STEP
DEPTH = 2 * STEP

profile = s3d.poly([
    (WIDTH / 2, -UPPER_HEIGHT / 2),
    (-WIDTH / 2, -UPPER_HEIGHT / 2),
    (-WIDTH / 2, HEIGHT - UPPER_HEIGHT / 2),
    (-STEP / 2, HEIGHT - UPPER_HEIGHT / 2),
    (-STEP / 2, UPPER_HEIGHT / 2),
    (STEP / 2, UPPER_HEIGHT / 2),
    (STEP / 2, HEIGHT - UPPER_HEIGHT / 2),
    (WIDTH / 2, HEIGHT - UPPER_HEIGHT / 2),
])
s3d.extrude("Extruded_Profile", profile, DEPTH)