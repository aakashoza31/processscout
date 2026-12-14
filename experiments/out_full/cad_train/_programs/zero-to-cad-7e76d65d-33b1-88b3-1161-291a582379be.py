import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 30
WALL_THICKNESS = 5
NOTCH_DEPTH = 8
CAVITY_WIDTH = OUTER_WIDTH - WALL_THICKNESS
LENGTH = 60
CHAMFER_SIZE = 1.5

x_offset = -OUTER_WIDTH / 2 + CAVITY_WIDTH / 2
profile = [
    (0, WALL_THICKNESS * 2),
    (CAVITY_WIDTH + x_offset, WALL_THICKNESS * 2),
    (CAVITY_WIDTH + x_offset, 0),
    (OUTER_WIDTH, 0),
    (OUTER_WIDTH, OUTER_HEIGHT),
    (WALL_THICKNESS, OUTER_HEIGHT),
    (WALL_THICKNESS, OUTER_HEIGHT - NOTCH_DEPTH),
    (0, OUTER_HEIGHT - NOTCH_DEPTH),
]
section = s3d.poly(profile, chamfer=CHAMFER_SIZE)
part = s3d.extrude("parametric_part", section, LENGTH)
s3d.at(part, x=-OUTER_WIDTH / 2, y=-OUTER_HEIGHT / 2)