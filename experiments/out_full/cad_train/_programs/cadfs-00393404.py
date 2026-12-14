import sand3d as s3d

HALF_WIDTH = 75
HALF_HEIGHT = 75
CORNER_RADIUS = 20
DEPTH = 150
HOLE_DIAMETER = 30
TOP_HOLE_X = 3.28
TOP_HOLE_Y = 8.48
SIDE_HOLE_Y = 0
SIDE_HOLE_Z = 75

body = s3d.extrude("RoundedBody", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=(TOP_HOLE_X, TOP_HOLE_Y))
side_hole = s3d.at(s3d.cylinder("SideHoleTool", HOLE_DIAMETER, 2 * HALF_WIDTH + HOLE_DIAMETER), x=-(HALF_WIDTH + HOLE_DIAMETER / 2), y=SIDE_HOLE_Y, z=SIDE_HOLE_Z, ry=90)
s3d.cut(body, side_hole)