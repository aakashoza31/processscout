import sand3d as s3d

SIDE = 38.1
EXTRUDE_DEPTH = 38.1
EXTRUDE_OFFSET = 25.4
BORE_RADIUS = 9.84
BORE_DEPTH = 12.7
BORE_OFFSET = 25.4

body = s3d.at(s3d.box("Part", SIDE, SIDE, EXTRUDE_DEPTH), z=EXTRUDE_OFFSET)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=body.face("bottom"))