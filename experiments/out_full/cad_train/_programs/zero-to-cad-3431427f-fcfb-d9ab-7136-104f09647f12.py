import sand3d as s3d

OUTER_MAJOR = 80
OUTER_MINOR = 50
THICKNESS = 12
SLOT_WIDTH = 10
SLOT_LENGTH = 40
SLOT_OFFSET_Y = 20
BLIND_HOLE_DIAMETER = 8
BLIND_HOLE_DEPTH = 8
FILLET_RADIUS = 3

base = s3d.extrude("Elliptical plate", s3d.ellipse(OUTER_MAJOR, OUTER_MINOR), THICKNESS)
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS)
slot = s3d.at(slot, y=SLOT_OFFSET_Y, z=0)
slot_other = s3d.at(s3d.copy(slot), y=-SLOT_OFFSET_Y)
s3d.cut(base, slot, slot_other)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(3, 1, OUTER_MAJOR / 4))
s3d.fillet(base, FILLET_RADIUS, edges="top bottom")