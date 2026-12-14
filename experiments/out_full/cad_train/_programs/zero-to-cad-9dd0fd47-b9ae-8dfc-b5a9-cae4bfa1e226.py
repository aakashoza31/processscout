import sand3d as s3d

LENGTH = 80.0
CROSS_WIDTH = 15.0
CROSS_HEIGHT = 30.0
WALL = 3.0
RIB = 2.0
BRACKET_THICK = 4.0
BRACKET_HEIGHT = 12.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 40.0
SPLIT_GAP = 0.5
CHAMFER = 0.5


def damper_half(x):
    body = s3d.box("Damper half", LENGTH / 2, CROSS_WIDTH, CROSS_HEIGHT)
    inner = s3d.at(s3d.box("Interior", LENGTH / 2 + WALL, CROSS_WIDTH - 2 * WALL, CROSS_HEIGHT - 2 * WALL), z=WALL)
    s3d.cut(body, inner)
    rib = s3d.at(s3d.box("Internal rib", LENGTH / 2, RIB, CROSS_HEIGHT - 2 * WALL), y=-CROSS_WIDTH / 2 + WALL + RIB / 2, z=WALL)
    s3d.join(body, rib)
    bracket = s3d.at(s3d.box("Bracket", LENGTH / 2, BRACKET_THICK, BRACKET_HEIGHT), y=CROSS_WIDTH / 2 - WALL - BRACKET_THICK / 2, z=(CROSS_HEIGHT - BRACKET_HEIGHT) / 2)
    other_bracket = s3d.transform(s3d.copy(bracket), mirror="y")
    s3d.join(body, bracket, other_bracket)
    hole_frame = s3d.Frame((0, 0, CROSS_HEIGHT / 2), normal=(0, 1, 0))
    s3d.hole(body, MOUNT_HOLE_DIA, depth=CROSS_WIDTH + 2 * WALL, on=hole_frame)
    body = s3d.at(body, x=x)
    s3d.chamfer(body, CHAMFER, angle=60)
    return body

left = damper_half(-LENGTH / 4 - SPLIT_GAP / 2)
right = damper_half(LENGTH / 4 + SPLIT_GAP / 2)
s3d.merge(left, right)