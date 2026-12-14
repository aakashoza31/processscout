import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 70
PLATE_THICKNESS = 5
RIB_WIDTH = 8
RIB_HEIGHT = 2
HOLE_RADIUS = 4
HOLE_DEPTH = 3
HOLE_SPACING = 30
SLOT_LENGTH = 25
SLOT_WIDTH = 5
CHAMFER_SIZE = 0.8

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
left = s3d.at(s3d.box("side_rib", RIB_WIDTH, PLATE_DEPTH, RIB_HEIGHT), x=-PLATE_WIDTH / 2 + RIB_WIDTH / 2, z=PLATE_THICKNESS)
right = s3d.at(s3d.copy(left), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2)
front = s3d.at(s3d.box("end_rib", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT), y=-PLATE_DEPTH / 2 + RIB_WIDTH / 2, z=PLATE_THICKNESS)
back = s3d.at(s3d.copy(front), y=PLATE_DEPTH / 2 - RIB_WIDTH / 2)
plate = s3d.join(plate, left, right, front, back)
s3d.hole(plate, HOLE_RADIUS * 2, depth=HOLE_DEPTH + 1, on=s3d.grid(3, 1, HOLE_SPACING).move(z=PLATE_THICKNESS + RIB_HEIGHT))
slot_tool = s3d.extrude("slot_tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + 2, both=True)
plate = s3d.cut(plate, slot_tool)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")