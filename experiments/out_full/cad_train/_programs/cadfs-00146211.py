import sand3d as s3d

ROD_RADIUS = 20.0
ROD_LENGTH = 700.0
HOLE_RADIUS = 11.0
HOLE_SPACING = 260.0
BLIND_HOLE_DEPTH = 25.4

body = s3d.at(s3d.cylinder("Rod", ROD_RADIUS * 2, ROD_LENGTH), ry=90, z=ROD_RADIUS)
s3d.hole(body, HOLE_RADIUS * 2, depth=BLIND_HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_SPACING))