import sand3d as s3d

OUTER_DIAMETER = 100.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_CENTER_RADIUS = (OUTER_DIAMETER / 2) - (SLOT_LENGTH / 2) - 5.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 1.5

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * PLATE_THICKNESS, both=True)
slot = s3d.at(slot, z=PLATE_THICKNESS / 2, on=s3d.ring(8, SLOT_CENTER_RADIUS))
s3d.cut(plate, slot)
rib = s3d.tube("reinforcing ring", CENTRAL_HOLE_DIAMETER + 2 * RIB_THICKNESS, CENTRAL_HOLE_DIAMETER, RIB_HEIGHT)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE * 0.5, angle=30)
