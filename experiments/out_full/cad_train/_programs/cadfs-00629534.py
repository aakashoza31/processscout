import sand3d as s3d
BODY_WIDTH = 20.0
STRAIGHT_LENGTH = 10.0
THICKNESS = 2.0
HOLE_DIAMETER = 5.0
EDGE_FILLET = 0.5
HOLE_X = -3.88
HOLE_Y = 7.27
body = s3d.at(s3d.extrude("Part", s3d.slot(BODY_WIDTH + STRAIGHT_LENGTH, BODY_WIDTH), THICKNESS), rz=90)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))
s3d.fillet(body, EDGE_FILLET, edges="bottom")