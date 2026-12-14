import sand3d as s3d

OUTER_RADIUS = 12.7
BORE_RADIUS = 4.0
THICKNESS = 5.08
BORE_DEPTH = 2.54
SEGMENTS = 128

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(part, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, 0, THICKNESS)).turn(rx=180))