import sand3d as s3d

HALF_WIDTH = 20.0
HALF_DEPTH = 20.0
TOP_LEFT = 912.5
TOP_RIGHT = 872.5
BOTTOM_LEFT = -912.5
BOTTOM_RIGHT = -872.5

profile = s3d.poly([(-HALF_WIDTH, 0), (HALF_WIDTH, BOTTOM_RIGHT - BOTTOM_LEFT), (HALF_WIDTH, TOP_RIGHT - BOTTOM_LEFT), (-HALF_WIDTH, TOP_LEFT - BOTTOM_LEFT)])
part = s3d.extrude("mesh", profile, 2 * HALF_DEPTH, both=True)
s3d.at(part, rx=90)