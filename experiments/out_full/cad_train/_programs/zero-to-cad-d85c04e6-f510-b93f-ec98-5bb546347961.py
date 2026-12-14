import sand3d as s3d

OVERALL_DIAMETER = 70.0
KNOB_HEIGHT = 20.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 14.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 1.5
WALL_THICKNESS = 2.0
RIB_HEIGHT = 2.0

knob = s3d.cylinder("Knob", OVERALL_DIAMETER, KNOB_HEIGHT)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH, r=FILLET_RADIUS), KNOB_HEIGHT - RIB_HEIGHT)
slot = s3d.at(slot, z=RIB_HEIGHT)
s3d.cut(knob, slot)
s3d.hole(knob, HOLE_DIAMETER, depth=KNOB_HEIGHT - RIB_HEIGHT, on=(0, 0, RIB_HEIGHT))