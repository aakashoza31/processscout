import sand3d as s3d

OUTER_RADIUS = 5.69
OUTER_DEPTH = 4.7625
HOLE_RADIUS = 1.87
HOLE_DEPTH = 3.175

body = s3d.at(s3d.extrude("hexagonal prism", s3d.polygon(6, OUTER_RADIUS * 2), OUTER_DEPTH), rz=45)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=body.face("bottom"))