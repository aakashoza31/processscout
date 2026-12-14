import sand3d as s3d

BASE_WIDTH = 101.6
BASE_LENGTH = 203.2
BASE_THICKNESS = 7.62
RIM_INNER_WIDTH = 100.0
RIM_INNER_LENGTH = 50.0
RIM_OUTER_WIDTH = 101.55
RIM_OUTER_LENGTH = 51.17
RIM_HEIGHT = 12.954
HOLE_WIDTH = 4.027
HOLE_LENGTH = 7.808
HOLE_X = 13.0
HOLE_Y = 80.0

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
slots = s3d.slot(HOLE_LENGTH, HOLE_WIDTH)
s3d.hole(base, HOLE_WIDTH, depth=BASE_THICKNESS, on=s3d.grid(2, 4, 2 * HOLE_X, 2 * HOLE_Y))
rim_outer = s3d.at(s3d.box("Rim", RIM_OUTER_WIDTH, RIM_OUTER_LENGTH, RIM_HEIGHT), z=BASE_THICKNESS)
rim_inner = s3d.at(s3d.box("Rim opening", RIM_INNER_WIDTH, RIM_INNER_LENGTH, RIM_HEIGHT + 2), z=BASE_THICKNESS - 1)
rim = s3d.cut(rim_outer, rim_inner)
base = s3d.join(base, rim)