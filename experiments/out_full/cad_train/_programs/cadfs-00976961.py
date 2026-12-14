import sand3d as s3d

HALF_WIDTH = 152.4
HALF_HEIGHT = 85.725
PLATE_THICKNESS = 2.54
EDGE_WIDTH = 2.54
TOP_STRIP_HEIGHT = 2.54
TOP_STRIP_DEPTH = 26.67
SIDE_STRIP_DEPTH = 40.64
HOLE_X = -24.13
HOLE_Y = 62.865
HOLE_RADIUS = 10.16
SLOT_LEFT = -41.91
SLOT_RIGHT = -13.97
SLOT_TOP = -73.025
SLOT_BOTTOM = -85.725
ARC_RADIUS = 10.16
ARC_CENTER_X = -24.13
ARC_CENTER_Y = -61.595
CUT_DEPTH = 100.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), PLATE_THICKNESS)
top_edge = s3d.at(s3d.box("Top edge", 2 * HALF_WIDTH, TOP_STRIP_HEIGHT, TOP_STRIP_DEPTH), y=HALF_HEIGHT - TOP_STRIP_HEIGHT / 2, z=PLATE_THICKNESS)
side_edge = s3d.box("Side edge", EDGE_WIDTH, 2 * HALF_HEIGHT, SIDE_STRIP_DEPTH)
side_edges = s3d.at(side_edge, x=-HALF_WIDTH + EDGE_WIDTH / 2, z=PLATE_THICKNESS)
other_side_edge = s3d.at(s3d.copy(side_edge), x=HALF_WIDTH - EDGE_WIDTH / 2, z=PLATE_THICKNESS)
s3d.join(plate, top_edge, side_edges, other_side_edge)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))
opening = s3d.poly([
    (SLOT_LEFT, SLOT_TOP),
    (SLOT_RIGHT, SLOT_TOP),
    (SLOT_RIGHT, ARC_CENTER_Y),
    s3d.arc(center=(ARC_CENTER_X, ARC_CENTER_Y), r=ARC_RADIUS, start=0, end=180),
    (SLOT_LEFT, ARC_CENTER_Y),
])
opening_tool = s3d.at(s3d.extrude("Lower opening", opening, CUT_DEPTH), z=-CUT_DEPTH / 2)
s3d.cut(plate, opening_tool)