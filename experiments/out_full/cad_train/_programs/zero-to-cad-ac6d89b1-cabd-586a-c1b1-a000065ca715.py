import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
BASE_THICKNESS = 3.0
WEB_EXTRA_THICK = 2.0
WEB_WIDTH = 10.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 5.0
CHAMFER_SIZE = 0.5

base = s3d.box("Base", PLATE_WIDTH, PLATE_DEPTH, BASE_THICKNESS)
web = s3d.at(s3d.box("Web", WEB_WIDTH, PLATE_DEPTH, WEB_EXTRA_THICK), z=BASE_THICKNESS)
s3d.join(base, web)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
slot_length = PLATE_DEPTH - 2 * SLOT_OFFSET
slot_center_x = -PLATE_WIDTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2
slot = s3d.at(s3d.extrude("Slot", s3d.slot(slot_length, SLOT_WIDTH), BASE_THICKNESS + WEB_EXTRA_THICK + 2 * BASE_THICKNESS), x=slot_center_x, z=-BASE_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=45)