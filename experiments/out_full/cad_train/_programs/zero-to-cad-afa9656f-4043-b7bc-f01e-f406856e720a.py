import sand3d as s3d

OUTER_RADIUS = 45.0
PLATE_THICKNESS = 8.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 4.0
INNER_HOLE_CIRCLE_RADIUS = 25.0
OUTER_HOLE_CIRCLE_RADIUS = 35.0
HOLES_PER_CIRCLE = 6
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_LENGTH = OUTER_RADIUS - POCKET_RADIUS - 2.0
RIB_OFFSET = (POCKET_RADIUS + OUTER_RADIUS) / 2.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, PLATE_THICKNESS)
slot = s3d.box("slot", OUTER_RADIUS * 2, SLOT_WIDTH, PLATE_THICKNESS)
base = s3d.join(base, slot)
pocket_tool = s3d.at(s3d.cylinder("pocket_tool", POCKET_RADIUS * 2, POCKET_DEPTH), z=PLATE_THICKNESS - POCKET_DEPTH)
base = s3d.cut(base, pocket_tool)
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
ribs = s3d.at(rib, x=RIB_OFFSET + RIB_LENGTH / 2, z=PLATE_THICKNESS, on=s3d.ring(4, 0))
base = s3d.join(base, ribs)