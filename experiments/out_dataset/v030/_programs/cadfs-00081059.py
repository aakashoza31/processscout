import sand3d as s3d

BASE_LENGTH = 18
BASE_WIDTH = 12
BASE_THICKNESS = 3
UPRIGHT_LENGTH = 14
UPRIGHT_WIDTH = 10
UPRIGHT_HEIGHT = 20
SLOT_WIDTH = 3
HOLE_DIAMETER = 4.2
HOLE_HEIGHT = 18.5
FOOT_LENGTH = 10.9
FOOT_WIDTH = 7.9
FOOT_THICKNESS = 2.5

base = s3d.at(s3d.box("Bracket", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=FOOT_THICKNESS)
upright_side_width = (UPRIGHT_WIDTH - SLOT_WIDTH) / 2
upright_center_offset = (SLOT_WIDTH + upright_side_width) / 2
upright = s3d.box("Upright", UPRIGHT_LENGTH, upright_side_width, UPRIGHT_HEIGHT)
upright_a = s3d.at(s3d.copy(upright), y=-upright_center_offset, z=BASE_THICKNESS + FOOT_THICKNESS)
upright_b = s3d.at(upright, y=upright_center_offset, z=BASE_THICKNESS + FOOT_THICKNESS)
s3d.join(base, upright_a, upright_b)
s3d.hole(base, HOLE_DIAMETER, on=s3d.Frame((0, 0, FOOT_THICKNESS + BASE_THICKNESS / 2 + HOLE_HEIGHT), normal=(0, 1, 0)))
foot = s3d.at(s3d.box("Foot", FOOT_LENGTH, FOOT_WIDTH, FOOT_THICKNESS), z=0)
s3d.join(base, foot)