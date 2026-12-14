import sand3d as s3d

BODY_LENGTH = 100
BODY_HEIGHT = 60
BODY_DEPTH = 30
CAVITY_LENGTH = 80
CAVITY_HEIGHT = 20
CAVITY_FLOOR = 5
HOLE_SPACING = 26
HOLE_RADIUS = 1.5
HOLE_DEPTH = BODY_DEPTH

body = s3d.box("Body", BODY_LENGTH, BODY_DEPTH, BODY_HEIGHT)
cavity = s3d.at(s3d.box("Cavity cutter", CAVITY_LENGTH, BODY_DEPTH + 2, CAVITY_HEIGHT), z=BODY_HEIGHT - CAVITY_HEIGHT)
s3d.cut(body, cavity)
front = s3d.Frame((0, -BODY_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, -1, 0))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_SPACING, on=front))