import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 70.0
PLATE_THICKNESS = 5.0
LIP_MARGIN = 8.0
LIP_HEIGHT = 3.0
HOLE_DIAMETER = 6.0
HOLE_PITCH = 20.0
CHAMFER_SIZE = 0.6
SLOT_LENGTH = 40.0
SLOT_WIDTH = 12.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
lip = s3d.at(s3d.box("raised_lip", PLATE_WIDTH - 2 * LIP_MARGIN, PLATE_DEPTH - 2 * LIP_MARGIN, LIP_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, lip)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_PITCH, -HOLE_PITCH * 3**0.5 / 2), (0, -HOLE_PITCH * 3**0.5 / 2), (HOLE_PITCH, -HOLE_PITCH * 3**0.5 / 2), (-HOLE_PITCH / 2, HOLE_PITCH * 3**0.5 / 2), (HOLE_PITCH / 2, HOLE_PITCH * 3**0.5 / 2), (HOLE_PITCH * 1.5, HOLE_PITCH * 3**0.5 / 2)])
slot_tool = s3d.at(s3d.extrude("slot_cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + LIP_HEIGHT + 2 * PLATE_THICKNESS), z=-PLATE_THICKNESS)
s3d.cut(plate, slot_tool)
s3d.chamfer(plate, CHAMFER_SIZE)