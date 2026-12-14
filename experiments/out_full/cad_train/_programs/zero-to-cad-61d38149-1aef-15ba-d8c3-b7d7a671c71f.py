import sand3d as s3d

WIDTH = 70.0
DEPTH = 20.0
HEIGHT = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 4.0

body = s3d.extrude("Spacer", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(body, FILLET_RADIUS, edges="top")
slots = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
slots = s3d.at(slots, on=s3d.grid(3, 1, 15.0).move(z=HEIGHT - SLOT_DEPTH))
s3d.cut(body, slots)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")