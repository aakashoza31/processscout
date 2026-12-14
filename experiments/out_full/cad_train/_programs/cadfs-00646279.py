import sand3d as s3d

HALF_WIDTH = 6.95
SMALL_HEX_RADIUS = 3.85
LARGE_HEX_RADIUS = 5
BASE_THICKNESS = 2
POCKET_DEPTH = 5
HEX_SIDES = 6

body = s3d.box("Square block with hexagonal recess", 2 * HALF_WIDTH, 2 * HALF_WIDTH, BASE_THICKNESS + POCKET_DEPTH)
s3d.at(body, z=0)
large = s3d.extrude("large hex pocket", s3d.polygon(HEX_SIDES, 2 * LARGE_HEX_RADIUS), POCKET_DEPTH)
s3d.at(large, z=BASE_THICKNESS)
s3d.cut(body, large)
small = s3d.extrude("small hex opening", s3d.polygon(HEX_SIDES, 2 * SMALL_HEX_RADIUS), BASE_THICKNESS)
s3d.cut(body, small)
