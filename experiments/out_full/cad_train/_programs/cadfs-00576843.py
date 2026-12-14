import sand3d as s3d

HALF_SIDE = 12.7
SIDE_LENGTH = 2 * HALF_SIDE
HOLE_RADIUS = 6.35
HOLE_DEPTH = 7.62
CYLINDER_SEGMENTS = 64

part = s3d.box("part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
faces = [
    s3d.Frame((0, 0, HALF_SIDE), (0, 0, 1)),
    s3d.Frame((0, 0, 0), (0, 0, -1)),
    s3d.Frame((HALF_SIDE, 0, HALF_SIDE), (1, 0, 0)),
    s3d.Frame((-HALF_SIDE, 0, HALF_SIDE), (-1, 0, 0)),
    s3d.Frame((0, HALF_SIDE, HALF_SIDE), (0, 1, 0)),
    s3d.Frame((0, -HALF_SIDE, HALF_SIDE), (0, -1, 0)),
]
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=faces)