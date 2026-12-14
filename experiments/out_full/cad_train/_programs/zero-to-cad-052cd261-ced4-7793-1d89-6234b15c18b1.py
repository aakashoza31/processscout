import sand3d as s3d

BASE_DIAMETER = 60.0
BASE_HEIGHT = 20.0
KNURL_DEPTH = 1.0
KNURL_WIDTH = 2.0
KNURL_COUNT = 12
LUG_WIDTH = 30.0
LUG_THICKNESS = 8.0
LUG_HEIGHT = 12.0
CLEARANCE_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5

base = s3d.cylinder("Part", BASE_DIAMETER, BASE_HEIGHT)
groove = s3d.box("knurl groove", KNURL_DEPTH, KNURL_WIDTH, BASE_HEIGHT + 2 * CHAMFER_DISTANCE)
groove = s3d.at(groove, z=BASE_HEIGHT / 2)
s3d.cut(base, s3d.at(groove, on=s3d.ring(KNURL_COUNT, BASE_DIAMETER / 2 - KNURL_DEPTH / 2)))
lug = s3d.box("lug", LUG_WIDTH, LUG_THICKNESS, LUG_HEIGHT)
lug = s3d.at(lug, x=BASE_DIAMETER / 2 + LUG_THICKNESS / 2)
s3d.join(base, lug)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=(BASE_DIAMETER / 2 + LUG_THICKNESS / 2, 0))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")