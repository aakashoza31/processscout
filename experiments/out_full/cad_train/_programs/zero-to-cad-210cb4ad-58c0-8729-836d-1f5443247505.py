import sand3d as s3d

BASE_RADIUS = 10
BASE_HEIGHT = 2
TOOTH_WIDTH = 2
TOOTH_DEPTH = 2
TOOTH_HEIGHT = 2
TOOTH_X = BASE_RADIUS

base = s3d.at(s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT), x=-TOOTH_WIDTH / 4)
tooth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_DEPTH, TOOTH_HEIGHT), x=TOOTH_X - TOOTH_WIDTH / 4, z=-TOOTH_HEIGHT / 2)
s3d.join(base, tooth)