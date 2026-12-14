import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
THICKNESS = 4.0
CHAMFER = 0.5
WEB_LENGTH = 40.0
WEB_WIDTH = 10.0
WEB_HEIGHT = 2.0
FILLET_RADIUS = 0.5
SLOT_LENGTH = 15.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 20.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 3.0
HOLE_PITCH = 50.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
web = s3d.at(s3d.extrude("web", s3d.rect(WEB_LENGTH, WEB_WIDTH, r=FILLET_RADIUS), WEB_HEIGHT), z=THICKNESS)
s3d.join(base, web)
slots = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS), on=s3d.grid(2, 1, WIDTH - 2 * SLOT_OFFSET), z=WEB_HEIGHT)
s3d.cut(base, slots)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH), cbore=(CBORE_DIAMETER, CBORE_DEPTH))