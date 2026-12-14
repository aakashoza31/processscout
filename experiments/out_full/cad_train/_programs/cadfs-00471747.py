import sand3d as s3d

BODY_LENGTH = 180.0
BODY_WIDTH = 35.0
BODY_DEPTH = 27.0
EDGE_CHAMFER = 1.0
SLOT_LEFT = -80.0
SLOT_RIGHT = 35.0
SLOT_BOTTOM = 3.5
SLOT_TOP = 12.5
SLOT_RADIUS = 3.0
SLOT_DEPTH = 15.0
HOLE_RADIUS = 2.0
HOLE_HEIGHT = 21.0
HOLE_DEPTH = 30.0

body = s3d.box("ParametricBody", BODY_LENGTH, BODY_WIDTH, BODY_DEPTH)
s3d.chamfer(body, EDGE_CHAMFER, angle=45)
slot_profile = s3d.rect(SLOT_RIGHT - SLOT_LEFT, SLOT_TOP - SLOT_BOTTOM, r=SLOT_RADIUS)
slot = s3d.extrude("side recess tool", slot_profile, SLOT_DEPTH)
slot = s3d.at(slot, x=(SLOT_LEFT + SLOT_RIGHT) / 2, y=BODY_WIDTH / 2, z=(SLOT_BOTTOM + SLOT_TOP) / 2, rx=90)
s3d.cut(body, slot)
hole_frame = s3d.Frame((-35, BODY_WIDTH / 2, HOLE_HEIGHT), normal=(0, 1, 0))
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.grid(2, 1, 90, on=hole_frame))