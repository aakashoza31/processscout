import sand3d as s3d

BORE_DIAMETER = 2.2
COLLAR_OUTER_DIAMETER = 4.0
COLLAR_LENGTH = 1.0
SET_SCREW_DIAMETER = 0.3
SET_SCREW_DEPTH = 0.2
KNURL_WIDTH = 0.15
KNURL_DEPTH = 0.05
KNURL_COUNT = 24
CHAMFER_SIZE = 0.04

collar = s3d.tube("collar", COLLAR_OUTER_DIAMETER, BORE_DIAMETER, COLLAR_LENGTH)
s3d.chamfer(collar, CHAMFER_SIZE, edges="top bottom", angle=10)
s3d.hole(collar, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=s3d.ring(2, (COLLAR_OUTER_DIAMETER - 2 * SET_SCREW_DEPTH) / 2).turn(ry=90))
knurl_tool = s3d.extrude("knurl pocket", s3d.rect(KNURL_WIDTH, COLLAR_LENGTH), KNURL_DEPTH)
knurl_tool = s3d.at(knurl_tool, z=KNURL_DEPTH / 2)
s3d.cut(collar, s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, (COLLAR_OUTER_DIAMETER - KNURL_DEPTH) / 2)))