import sand3d as s3d

HALF_WIDTH = 60.325
HALF_HEIGHT = 49.276
THICKNESS = 12.7
INNER_HALF_WIDTH = 27.051
SLOT_INNER_Y = 30.226
SLOT_OUTER_Y = 49.276
SMALL_SLOT_INNER_X = 23.8125
SMALL_SLOT_OUTER_X = 36.5125
SMALL_SLOT_INNER_Y = 37.211
SMALL_SLOT_OUTER_Y = 42.291
EDGE_SLOT_OUTER_X = 60.325
EDGE_SLOT_INNER_X = 52.705
EDGE_SLOT_BOTTOM_Y = -30.226
EDGE_SLOT_TOP_Y = -17.526

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, THICKNESS)
upper = s3d.extrude("upper opening", s3d.rect(2 * INNER_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y), 3 * THICKNESS)
s3d.at(upper, y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-THICKNESS)
lower = s3d.extrude("lower opening", s3d.rect(2 * INNER_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y), 3 * THICKNESS)
s3d.at(lower, y=-(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=-THICKNESS)
s3d.cut(plate, upper, lower)
small = s3d.extrude("small opening", s3d.rect(SMALL_SLOT_OUTER_X - SMALL_SLOT_INNER_X, SMALL_SLOT_OUTER_Y - SMALL_SLOT_INNER_Y), 3 * THICKNESS)
s3d.at(small, x=(SMALL_SLOT_INNER_X + SMALL_SLOT_OUTER_X) / 2, y=(SMALL_SLOT_INNER_Y + SMALL_SLOT_OUTER_Y) / 2, z=-THICKNESS)
small_tools = [small]
for x, y in [(-1, 1), (1, -1), (-1, -1)]:
    tool = s3d.copy(small)
    s3d.at(tool, x=x * (SMALL_SLOT_INNER_X + SMALL_SLOT_OUTER_X) / 2, y=y * (SMALL_SLOT_INNER_Y + SMALL_SLOT_OUTER_Y) / 2)
    small_tools.append(tool)
s3d.cut(plate, small_tools)
edge = s3d.extrude("edge opening", s3d.rect(EDGE_SLOT_OUTER_X - EDGE_SLOT_INNER_X, EDGE_SLOT_TOP_Y - EDGE_SLOT_BOTTOM_Y), 3 * THICKNESS)
s3d.at(edge, x=(EDGE_SLOT_INNER_X + EDGE_SLOT_OUTER_X) / 2, y=(EDGE_SLOT_BOTTOM_Y + EDGE_SLOT_TOP_Y) / 2, z=-THICKNESS)
edge2 = s3d.copy(edge)
s3d.at(edge2, x=-(EDGE_SLOT_INNER_X + EDGE_SLOT_OUTER_X) / 2)
s3d.cut(plate, edge, edge2)