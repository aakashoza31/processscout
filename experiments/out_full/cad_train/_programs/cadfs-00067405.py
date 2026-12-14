import sand3d as s3d

OUTER_WIDTH = 25.0
OUTER_DEPTH = 25.0
OUTER_HEIGHT = 25.0
OUTER_CORNER_RADIUS = 5.0
TOP_EDGE_FILLET = 0.5
HOLE_SQUARE_WIDTH = 12.0
HOLE_CIRCLE_RADIUS = 7.0

part = s3d.extrude("part", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=OUTER_CORNER_RADIUS), OUTER_HEIGHT)
s3d.at(part, z=0, anchor="bottom")
s3d.fillet(part, TOP_EDGE_FILLET, edges="top")
s3d.cut(part, s3d.at(s3d.box("square cutter", HOLE_SQUARE_WIDTH, HOLE_SQUARE_WIDTH, OUTER_HEIGHT + 4.0), z=-2.0))
s3d.hole(part, HOLE_CIRCLE_RADIUS * 2.0)