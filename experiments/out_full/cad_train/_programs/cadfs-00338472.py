import sand3d as s3d
LENGTH = 10.0
OUTER_RADIUS = 5.0
BORE_RADIUS = 4.4
BORE_DEPTH = 8.509
body = s3d.cylinder("RevolvedCylinder", OUTER_RADIUS * 2, LENGTH)
body = s3d.at(body, x=-LENGTH / 2, ry=90)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=body.face("-X"))