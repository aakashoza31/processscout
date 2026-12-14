import sand3d as s3d

HALF_WIDTH = 60
BASE_BOTTOM = -5
BASE_TOP = 5
ARCH_RISE = 60
DEPTH = 80
CAVITY_HALF_WIDTH = 40
CAVITY_RADIUS = 40
HOLE_RADIUS = 5
SLOT_WIDTH = 10
SLOT_HEIGHT = 10
SLOT_X = 40
SLOT_Z_1 = 0
SLOT_Z_2 = 40
SLOT_Z_3 = -48.85

body = s3d.extrude("Arch", s3d.poly([(-HALF_WIDTH, BASE_BOTTOM), (HALF_WIDTH, BASE_BOTTOM), (HALF_WIDTH, BASE_TOP), s3d.arc(center=(0, BASE_TOP), r=HALF_WIDTH, start=0, end=180)]), DEPTH)
opening = s3d.extrude("Opening", s3d.poly([(CAVITY_HALF_WIDTH, BASE_TOP), s3d.arc(center=(0, BASE_TOP), r=CAVITY_RADIUS, start=0, end=180)]), DEPTH + 2)
opening = s3d.at(opening, z=-1)
s3d.cut(body, opening)
s3d.hole(body, HOLE_RADIUS * 2, on=[s3d.Frame((0, BASE_TOP, 0)), s3d.Frame((40, BASE_TOP, 0)), s3d.Frame((-40, BASE_TOP, 0))])
slot1 = s3d.box("slot1", SLOT_WIDTH, 30, SLOT_HEIGHT)
slot1 = s3d.at(slot1, x=SLOT_X, z=DEPTH / 2 + SLOT_Z_1 - SLOT_HEIGHT / 2)
s3d.cut(body, slot1)
slot2 = s3d.box("slot2", SLOT_WIDTH, 30, SLOT_HEIGHT)
slot2 = s3d.at(slot2, x=SLOT_X, z=DEPTH / 2 + SLOT_Z_2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot2)