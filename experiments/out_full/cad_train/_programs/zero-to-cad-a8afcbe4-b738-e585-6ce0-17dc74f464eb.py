import sand3d as s3d

OUTER_DIA = 60.0
INNER_DIA = 30.0
HEIGHT = 12.0
SLOT_LENGTH = 8.0
SLOT_WIDTH = 3.0
NUM_SLOTS = 6
BOTTOM_RADIUS = 2.0
CENTRAL_HOLE = 8.0

part = s3d.extrude("Spacer", s3d.circle(OUTER_DIA), HEIGHT)
s3d.hole(part, CENTRAL_HOLE)
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH + 0.1, SLOT_WIDTH), HEIGHT + 0.2)
slot = s3d.at(slot, z=-0.1, on=s3d.ring(NUM_SLOTS, OUTER_DIA / 2 - SLOT_LENGTH / 2 + 0.05))
s3d.cut(part, slot)
s3d.fillet(part, BOTTOM_RADIUS, edges="bottom")