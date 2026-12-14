import sand3d as s3d

DIAMETER = 80
THICKNESS = 10
CENTER_HOLE = 30
BOLT_HOLE = 8
BOLT_RADIUS = 30
SLOT_LENGTH = 22
SLOT_WIDTH = 4
OPEN_SLOT_RADIUS = 31
CLOSED_SLOT_RADIUS = 29
CLOSED_SLOT_LENGTH = 18

plate = s3d.cylinder("plate", DIAMETER, THICKNESS)
s3d.hole(plate, CENTER_HOLE)
s3d.hole(plate, BOLT_HOLE, on=s3d.ring(4, BOLT_RADIUS, start=45, angle=360))
open_slots = s3d.at(s3d.extrude("open slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS), on=s3d.ring(2, OPEN_SLOT_RADIUS, start=0, angle=180))
closed_slots = s3d.at(s3d.extrude("closed slot cutter", s3d.slot(CLOSED_SLOT_LENGTH, SLOT_WIDTH), THICKNESS), on=s3d.ring(2, CLOSED_SLOT_RADIUS, start=90, angle=180))
s3d.cut(plate, open_slots, closed_slots)