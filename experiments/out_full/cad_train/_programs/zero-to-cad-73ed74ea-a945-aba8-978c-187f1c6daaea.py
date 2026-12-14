import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 12.0
PAD_DIAMETER = 30.0
PAD_DEPTH = 3.0
OUTER_CHAMFER = 2.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 3.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 5.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=OUTER_CHAMFER), BASE_THICKNESS)
rib_y = BASE_WIDTH / 2 - RIB_THICKNESS / 2
rib_x = BASE_LENGTH / 2 - RIB_THICKNESS / 2
rib_front = s3d.at(s3d.extrude("Rib", s3d.rect(BASE_LENGTH, RIB_THICKNESS), RIB_HEIGHT), y=-rib_y, z=-RIB_HEIGHT)
rib_back = s3d.at(s3d.extrude("Rib", s3d.rect(BASE_LENGTH, RIB_THICKNESS), RIB_HEIGHT), y=rib_y, z=-RIB_HEIGHT)
rib_left = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, BASE_WIDTH), RIB_HEIGHT), x=-rib_x, z=-RIB_HEIGHT)
rib_right = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, BASE_WIDTH), RIB_HEIGHT), x=rib_x, z=-RIB_HEIGHT)
s3d.join(base, rib_front, rib_back, rib_left, rib_right)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[(HOLE_SPACING, 0), (-HOLE_SPACING / 2, HOLE_SPACING * 0.866), (-HOLE_SPACING / 2, -HOLE_SPACING * 0.866)])