import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIA = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
CHAMFER_DIST = 1.0
BOSS_THICKNESS = 4.0
BOSS_HEIGHT = 3.0

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
slot_offset = OUTER_DIAMETER / 2 - SLOT_LENGTH / 2
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2 * CHAMFER_DIST)
slots = s3d.at(slot, on=s3d.ring(4, slot_offset), z=-CHAMFER_DIST)
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)