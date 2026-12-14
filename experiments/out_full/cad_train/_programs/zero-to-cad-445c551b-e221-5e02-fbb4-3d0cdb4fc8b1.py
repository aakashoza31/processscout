import sand3d as s3d

BASE_WIDTH_BACK = 80.0
BASE_HEIGHT_BACK = 60.0
BASE_WIDTH_FRONT = 70.0
BASE_HEIGHT_FRONT = 55.0
BRACKET_DEPTH = 20.0
SLOT_HEIGHT = 15.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = BRACKET_DEPTH
SLOT_BOTTOM = 10.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 20.0
CHAMFER_SIZE = 1.5

body = s3d.loft("WallMountBracket", s3d.at(s3d.rect(BASE_WIDTH_BACK, BASE_HEIGHT_BACK), z=0), s3d.at(s3d.rect(BASE_WIDTH_FRONT, BASE_HEIGHT_FRONT), z=BRACKET_DEPTH))
side = s3d.Frame((BASE_WIDTH_FRONT / 2 + CHAMFER_SIZE + 1.0, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1))
slot_profile = s3d.poly([(0, SLOT_BOTTOM), (SLOT_WIDTH, SLOT_BOTTOM + SLOT_HEIGHT / 2), (0, SLOT_BOTTOM + SLOT_HEIGHT)])
slot = s3d.extrude("Dovetail cutter", slot_profile, SLOT_DEPTH + 2.0 * (CHAMFER_SIZE + 1.0), on=side)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
s3d.chamfer(body, CHAMFER_SIZE, angle=1.0)