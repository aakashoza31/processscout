import sand3d as s3d

LENGTH = 914.4
WIDTH = 76.2
DEPTH = 50.8
HOLE_DIAMETER = 12.7
HOLE_Y = -25.4
HOLE_PITCH_OUTER = 787.4
HOLE_PITCH_INNER = 262.636
HOLE_DEPTH = 47.625
SLOT_RADIUS = 9.525
SLOT_LEFT = -406.4
SLOT_RIGHT = 406.4
SLOT_DEPTH = 25.4

body = s3d.box("Body", LENGTH, WIDTH, DEPTH)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_PITCH_OUTER).move(y=HOLE_Y))
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_PITCH_INNER).move(y=HOLE_Y))
slot_length = SLOT_RIGHT - SLOT_LEFT + 2 * SLOT_RADIUS
slot = s3d.extrude("slot cutter", s3d.slot(slot_length, 2 * SLOT_RADIUS), SLOT_DEPTH)
slot = s3d.at(slot, y=0, z=DEPTH-SLOT_DEPTH)
s3d.cut(body, slot)