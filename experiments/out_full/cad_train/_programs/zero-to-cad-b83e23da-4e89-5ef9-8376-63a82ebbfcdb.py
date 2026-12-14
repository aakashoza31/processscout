import sand3d as s3d
OUTER_RADIUS = 45
HUB_RADIUS = 12
DISC_THICKNESS = 8
SLOT_WIDTH = 6
SLOT_DEPTH = OUTER_RADIUS - HUB_RADIUS - 5
NUM_SLOTS = 7
FILLET_RADIUS = 2
HUB_BORE_DIAMETER = 6
VENT_HOLE_DIAMETER = 3
VENT_HOLE_PITCH = 15
VENT_ROWS = 2
VENT_COLS = 3
RELIEF_DEPTH = 2
RELIEF_OFFSET = 5

body = s3d.cylinder("Disc", OUTER_RADIUS * 2, DISC_THICKNESS)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
s3d.hole(body, HUB_BORE_DIAMETER)
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, DISC_THICKNESS + 2 * FILLET_RADIUS)
slots = s3d.at(slot, z=-FILLET_RADIUS, on=s3d.ring(NUM_SLOTS, 0))
s3d.cut(body, slots)
s3d.hole(body, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_HOLE_PITCH, VENT_HOLE_PITCH))
relief_width = OUTER_RADIUS * 2 - 2 * RELIEF_OFFSET
relief = s3d.box("Bottom relief cutter", relief_width, relief_width, RELIEF_DEPTH)
s3d.cut(body, relief)