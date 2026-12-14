import sand3d as s3d

OUTER_DIAMETER = 90.0
INNER_DIAMETER = 30.0
COLLAR_HEIGHT = 20.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_COUNT = 6
CLEARANCE_HOLE_RADIUS = (OUTER_DIAMETER / 2 + INNER_DIAMETER / 2) / 2
CHAMFER_SIZE = 1.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 3.0

collar = s3d.extrude("Collar", s3d.circle(OUTER_DIAMETER), COLLAR_HEIGHT)
s3d.hole(collar, INNER_DIAMETER)
relief = s3d.cylinder("Groove cutter", OUTER_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH)
relief = s3d.at(relief, z=COLLAR_HEIGHT / 2 - GROOVE_DEPTH / 2)
s3d.cut(collar, relief)
slit = s3d.box("Top slit cutter", OUTER_DIAMETER + 2 * CHAMFER_SIZE, CHAMFER_SIZE, CHAMFER_SIZE)
slit = s3d.at(slit, z=COLLAR_HEIGHT - CHAMFER_SIZE / 2)
s3d.cut(collar, slit)