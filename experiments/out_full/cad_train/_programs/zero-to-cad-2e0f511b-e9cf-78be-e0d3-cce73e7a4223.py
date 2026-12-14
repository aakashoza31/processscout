import sand3d as s3d
OUTER_RADIUS = 30
WALL_THICKNESS = 5
SOCKET_DEPTH = 15
OUTER_FILLET = 2
GROOVE_WIDTH = 2
GROOVE_DEPTH = 1
SLOT_WIDTH = 4
SLOT_LENGTH = 20
SLOT_ANGLE = 45
SLOT_OFFSET = 12
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
GROOVE_OUTER = INNER_RADIUS - GROOVE_WIDTH / 2
GROOVE_INNER = INNER_RADIUS - GROOVE_WIDTH * 1.5
SLOT_CUTTER_DEPTH = SOCKET_DEPTH

base = s3d.cylinder("Socket", OUTER_RADIUS * 2, SOCKET_DEPTH)
s3d.fillet(base, OUTER_FILLET, edges="top")
groove = s3d.tube("annular groove tool", GROOVE_OUTER * 2, GROOVE_INNER * 2, GROOVE_DEPTH)
groove = s3d.at(groove, z=SOCKET_DEPTH - GROOVE_DEPTH)
s3d.cut(base, groove)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_CUTTER_DEPTH / 2)
slot_frames = [s3d.Frame((SLOT_OFFSET, SLOT_OFFSET, 0)).turn(rz=SLOT_ANGLE), s3d.Frame((-SLOT_OFFSET, -SLOT_OFFSET, 0)).turn(rz=SLOT_ANGLE)]
slots = s3d.at(slot, on=slot_frames)
s3d.cut(base, slots)