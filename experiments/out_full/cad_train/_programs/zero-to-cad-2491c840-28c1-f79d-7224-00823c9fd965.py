import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 2.5
HOLE_SPACING = 40.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
plate = s3d.at(plate, x=PLATE_WIDTH / 2)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3)
slot = s3d.at(slot, z=-PLATE_THICKNESS)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_SPACING / 2, 0), cbore=(CBORE_DIAMETER, CBORE_DEPTH))