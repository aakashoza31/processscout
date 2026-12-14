import sand3d as s3d

OUTER_RADIUS = 40
WALL_THICKNESS = 4
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CAP_LENGTH = 20
FLANGE_LENGTH = 6
FLANGE_OUTER_RADIUS = OUTER_RADIUS + 10
SLOT_WIDTH = 5
SLOT_HEIGHT = 12
SLOT_SPACING = 15
NUM_SLOTS = 3
HOLE_DIAMETER = 6
HOLE_DEPTH = 10
EDGE_CHAMFER = 0.5
CUTTER_EXTRA_DEPTH = 2
CAVITY_BOTTOM = WALL_THICKNESS
CAVITY_TOP = CAP_LENGTH + FLANGE_LENGTH - WALL_THICKNESS
CAVITY_RADIUS = INNER_RADIUS
BODY_HEIGHT = CAP_LENGTH

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_LENGTH), z=CAP_LENGTH)
s3d.join(body, flange)
cavity_height = CAVITY_TOP - CAVITY_BOTTOM
cavity = s3d.at(s3d.cylinder("Cavity", 2 * CAVITY_RADIUS, cavity_height), z=CAVITY_BOTTOM)
s3d.cut(body, cavity)

def slot(z):
    cutter = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), WALL_THICKNESS + CUTTER_EXTRA_DEPTH)
    cutter = s3d.at(cutter, x=OUTER_RADIUS - WALL_THICKNESS / 2, y=0, z=z, rx=90)
    s3d.cut(body, cutter)

slot(CAP_LENGTH / 2 - ((NUM_SLOTS - 1) / 2) * SLOT_SPACING)
slot(CAP_LENGTH / 2)
slot(CAP_LENGTH / 2 + ((NUM_SLOTS - 1) / 2) * SLOT_SPACING)

hole_tool = s3d.cylinder("Hole cutter", HOLE_DIAMETER, HOLE_DEPTH)
hole_tool = s3d.at(hole_tool, x=OUTER_RADIUS - WALL_THICKNESS / 2, y=0, z=CAP_LENGTH / 2, rx=-90)
s3d.cut(body, hole_tool)
s3d.chamfer(body, EDGE_CHAMFER, edges="top", angle=30)