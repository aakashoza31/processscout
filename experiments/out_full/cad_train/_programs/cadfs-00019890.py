import sand3d as s3d

BASE_HALF_X = 46.2
BASE_HALF_Y = 58.85
BASE_DEPTH = 4.0
RAIL_WIDTH = 4.0
RAIL_LENGTH = 20.0
RAIL_OFFSET_X = 40.2
RAIL_OFFSET_Y = 44.85
RAIL_HEIGHT = 5.0

base = s3d.box("ParametricSolid", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_DEPTH)
rails = s3d.at(
    s3d.box("rail", RAIL_WIDTH, RAIL_LENGTH, RAIL_HEIGHT),
    on=s3d.grid(2, 2, 2 * RAIL_OFFSET_X, 2 * RAIL_OFFSET_Y),
    z=BASE_DEPTH,
)
s3d.join(base, rails)