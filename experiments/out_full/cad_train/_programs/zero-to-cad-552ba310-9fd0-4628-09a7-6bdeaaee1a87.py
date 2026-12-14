import sand3d as s3d

WIDTH = 80
HEIGHT = 20
THICKNESS = 10
WALL_THICKNESS = 0.8
SLOT_WIDTH = 3
SLOT_HEIGHT = 8
SLOT_SPACING = 5
NUM_SLOTS = 3
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
CORNER_RADIUS = 4

part = s3d.extrude("part", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), THICKNESS)
part = s3d.at(part, x=0, y=-THICKNESS / 2, z=HEIGHT / 2, rx=90)
cutters = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS + 2), x=-20, y=-THICKNESS / 2 - 1, z=HEIGHT / 2, rx=90)
cutters = s3d.at(cutters, x=-25, y=-THICKNESS / 2 - 1, z=HEIGHT / 2, rx=90)
cutters = s3d.at(cutters, x=-15, y=-THICKNESS / 2 - 1, z=HEIGHT / 2, rx=90)
s3d.cut(part, cutters)
