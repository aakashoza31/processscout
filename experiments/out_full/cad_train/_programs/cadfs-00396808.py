import sand3d as s3d

OUTER_WIDTH = 49.31
OUTER_HEIGHT = 51.75
OUTER_DEPTH = 25.4
OPENING_WIDTH = 21.25 - 5.59
OPENING_HEIGHT = 45.65 - 6.2
OPENING_BOTTOM = 6.2
OPENING_DEPTH = 46.99

body = s3d.box("Mesh", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity_frame = s3d.Frame(origin=(-OUTER_WIDTH / 2, OPENING_BOTTOM + OPENING_HEIGHT / 2 - OUTER_HEIGHT / 2, OUTER_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
cutter = s3d.extrude("Cavity", s3d.rect(OPENING_HEIGHT, OPENING_WIDTH), OPENING_DEPTH, on=cavity_frame)
s3d.cut(body, cutter)