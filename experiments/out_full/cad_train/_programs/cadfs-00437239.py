import sand3d as s3d

BODY_RADIUS = 3.47
BODY_DEPTH = 19.05
FLANGE_RADIUS = 6.33
FLANGE_DEPTH = 1.27
HOLE_RADIUS = 1.14
HOLE_CENTER_Z = -5.6
HOLE_DEPTH = 25.4

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_DEPTH), z=BODY_DEPTH - FLANGE_DEPTH / 2)
body = s3d.join(body, flange)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_DEPTH / 2, 0, HOLE_CENTER_Z + BODY_DEPTH / 2), normal=(1, 0, 0)), depth=HOLE_DEPTH)