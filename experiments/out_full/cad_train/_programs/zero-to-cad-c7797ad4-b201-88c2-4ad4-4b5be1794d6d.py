import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 6.0
DEPTH = 20.0
RIB_WIDTH = 8.0
RIB_DEPTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS - 10.0
CHAMFER_SIZE = 0.5

part = s3d.extrude("OctagonalBracket", s3d.polygon(8, OUTER_DIAMETER), DEPTH / 2)
opening = s3d.extrude("InnerOpening", s3d.polygon(8, OUTER_DIAMETER - 2 * WALL_THICKNESS), DEPTH / 2)
s3d.cut(part, opening)
ribs = s3d.at(s3d.box("RibPocket", RIB_WIDTH, RIB_WIDTH, RIB_DEPTH), on=s3d.ring(8, OUTER_DIAMETER / 2 - RIB_WIDTH / 2), z=DEPTH / 2 - RIB_DEPTH)
s3d.cut(part, ribs)
s3d.chamfer(part, CHAMFER_SIZE, edges="top")