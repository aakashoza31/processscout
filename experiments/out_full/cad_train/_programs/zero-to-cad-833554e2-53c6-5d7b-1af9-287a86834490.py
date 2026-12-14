import sand3d as s3d

SHAFT_DIAMETER = 30.0
OUTER_DIAMETER = 70.0
COLLAR_LENGTH = 25.0
KNURL_HEIGHT = 2.0
KNURL_WIDTH = 4.0
KNURL_COUNT = 30
HOLE_DIAMETER = 6.0
HOLE_COUNT = 5
CHAMFER_SIZE = 1.0

collar = s3d.cylinder("Collar", OUTER_DIAMETER, COLLAR_LENGTH)
s3d.hole(collar, SHAFT_DIAMETER)
knurl_cutter = s3d.extrude("knurl cutter", s3d.rect(KNURL_HEIGHT + CHAMFER_SIZE + KNURL_HEIGHT / 2, KNURL_WIDTH), COLLAR_LENGTH + 2 * CHAMFER_SIZE)
knurl_cutter = s3d.at(knurl_cutter, x=OUTER_DIAMETER / 2 - KNURL_HEIGHT / 2, z=-CHAMFER_SIZE)
s3d.cut(collar, s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, 0)))
s3d.hole(collar, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_DIAMETER / 2 - (OUTER_DIAMETER - SHAFT_DIAMETER) / 4))