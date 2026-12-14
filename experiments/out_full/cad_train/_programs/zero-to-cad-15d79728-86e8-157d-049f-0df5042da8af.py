import sand3d as s3d

KNOB_LENGTH = 80.0
KNOB_WIDTH = 30.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CIRCLE_DIAMETER = 8.0

front = s3d.Frame((0, KNOB_WIDTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
knob = s3d.box("Knob", KNOB_LENGTH, KNOB_WIDTH, KNOB_HEIGHT)
s3d.fillet(knob, FILLET_RADIUS, edges="side")
s3d.pocket(knob, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=WALL_THICKNESS * 2, on=s3d.grid(7, 1, RIB_SPACING, on=front))
s3d.pocket(knob, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=KNOB_HEIGHT, on=front)
s3d.hole(knob, CIRCLE_DIAMETER, depth=KNOB_HEIGHT, on=front)