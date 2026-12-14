import sand3d as s3d
OUTER_DIAMETER = 75.0
BODY_DEPTH = 12.5
FILLET_RADIUS = 1.5
SQUARE_SIDE = 3.0
body = s3d.cylinder("Filleted disk", OUTER_DIAMETER, BODY_DEPTH)
s3d.fillet(body, FILLET_RADIUS, edges=["top", "bottom"])
cutter = s3d.at(s3d.extrude("Square cutter", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), BODY_DEPTH * 2), z=-BODY_DEPTH / 2)
s3d.cut(body, cutter)