import sand3d as s3d

PLATE_LENGTH = 228.0
PLATE_WIDTH = 110.0
PLATE_THICKNESS = 3.0
SLOT_LENGTH = 180.0
SLOT_WIDTH = 33.0
SLOT_CORNER_RADIUS = 5.0
HOLE_DIAMETER = 15.0
HOLE_SPACING = 70.1

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_CORNER_RADIUS), PLATE_THICKNESS)
slot = s3d.at(slot, x=0.0, y=-13.5, z=0.0)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(x=36.1, y=41.0))