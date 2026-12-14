import sand3d as s3d

BODY_WIDTH = 8.382
BODY_LENGTH = 25.4
BODY_DEPTH = 6.35
OUTER_RADIUS = 3.937
INNER_RADIUS = 2.921
HOLE_RADIUS = 2.286
HOLE_DEPTH = 0.762
HOLE_HEIGHT = 2.9972
BOOLEAN_MARGIN = 0.2

X_SHIFT = (OUTER_RADIUS + BODY_WIDTH / 2) / 2

part = s3d.at(s3d.box("Part", BODY_WIDTH, BODY_LENGTH, BODY_DEPTH), x=X_SHIFT, y=0)


def scallop(center_y):
    side_x = X_SHIFT - BODY_WIDTH / 2
    outer = s3d.at(s3d.cylinder("outer scallop", 2 * OUTER_RADIUS, BODY_DEPTH), x=side_x, y=center_y)
    outer_half = s3d.at(s3d.box("outer half", OUTER_RADIUS + BOOLEAN_MARGIN, 2 * OUTER_RADIUS + BOOLEAN_MARGIN, BODY_DEPTH + BOOLEAN_MARGIN), x=side_x - OUTER_RADIUS / 2, y=center_y, z=-BOOLEAN_MARGIN / 2)
    s3d.intersect(outer, outer_half)
    s3d.join(part, outer)

    inner = s3d.at(s3d.cylinder("inner scallop", 2 * INNER_RADIUS, BODY_DEPTH + BOOLEAN_MARGIN), x=side_x, y=center_y, z=-BOOLEAN_MARGIN / 2)
    inner_half = s3d.at(s3d.box("inner half", INNER_RADIUS + BOOLEAN_MARGIN, 2 * INNER_RADIUS + BOOLEAN_MARGIN, BODY_DEPTH + 2 * BOOLEAN_MARGIN), x=side_x - INNER_RADIUS / 2, y=center_y, z=-BOOLEAN_MARGIN / 2)
    s3d.intersect(inner, inner_half)
    s3d.cut(part, inner)

scallop(4.064 - BODY_LENGTH / 2)
scallop(12.827 - BODY_LENGTH / 2)
scallop(21.463 - BODY_LENGTH / 2)

side_x = X_SHIFT + BODY_WIDTH / 2
hole_frames = [
    s3d.Frame((side_x, 6.35 - BODY_LENGTH / 2, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((side_x, 12.7 - BODY_LENGTH / 2, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((side_x, 19.05 - BODY_LENGTH / 2, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)),
]
s3d.hole(part, 2 * HOLE_RADIUS, on=hole_frames, depth=HOLE_DEPTH)