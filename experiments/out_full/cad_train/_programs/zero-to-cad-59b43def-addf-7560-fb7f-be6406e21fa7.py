import sand3d as s3d

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 30.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
SPRING_SEAT_RADIUS = SHAFT_RADIUS - 2.0
SPRING_SEAT_DEPTH = 3.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 10.0
CHAMFER_DIST = 0.8

knob = s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, shaft)
s3d.hole(knob, SPRING_SEAT_RADIUS * 2, depth=SPRING_SEAT_DEPTH, on=(0, 0, KNOB_HEIGHT + SHAFT_HEIGHT - SPRING_SEAT_DEPTH))
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, KNOB_RADIUS * 4, SLOT_HEIGHT), y=KNOB_RADIUS * 2, z=KNOB_HEIGHT / 2 - SLOT_HEIGHT / 2)
slot2 = s3d.at(s3d.box("slot_other", SLOT_WIDTH, KNOB_RADIUS * 4, SLOT_HEIGHT), y=-KNOB_RADIUS * 2, z=KNOB_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(knob, slot, slot2)
s3d.chamfer(knob, CHAMFER_DIST, angle=30)
