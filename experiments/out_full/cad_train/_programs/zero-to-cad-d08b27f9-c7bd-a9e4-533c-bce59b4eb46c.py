import sand3d as s3d

WIDTH = 92.5
DEPTH = 90
THICKNESS = 6
BODY_WIDTH = 80.5
BODY_CENTER = 6
TAB_LENGTH = 12
TAB_HALF_DEPTH = 12
SLOT_WIDTH = 9
SLOT_DEPTH = 7
NOTCH_PITCH = 20

plate = s3d.extrude("plate", s3d.rect(BODY_WIDTH, DEPTH), THICKNESS)
plate = s3d.at(plate, x=BODY_CENTER)
slots = s3d.at(s3d.extrude("edge notches", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), THICKNESS + 2), x=WIDTH / 2, on=s3d.grid(1, 3, 0, NOTCH_PITCH), z=-1)
s3d.cut(plate, slots)
tab = s3d.extrude("triangular tab", s3d.poly([(-BODY_WIDTH / 2 + BODY_CENTER, -TAB_HALF_DEPTH), (-WIDTH / 2, 0), (-BODY_WIDTH / 2 + BODY_CENTER, TAB_HALF_DEPTH)]), THICKNESS)
s3d.join(plate, tab)
s3d.chamfer(plate, 1, edges="top bottom")