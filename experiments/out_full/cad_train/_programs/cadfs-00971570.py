import sand3d as s3d

OUTER_RADIUS = 12.5
BODY_LENGTH = 45.0
BODY_START = 25.0
LOBE_RADIUS = 1.6
LOBE_PITCH_RADIUS = 12.5
LOBE_COUNT = 8
BORE_RADIUS = 9.15
BORE_DEPTH = 40.0
BORE_START = BODY_START + BODY_LENGTH - BORE_DEPTH
EDGE_CHAMFER = 0.7

body = s3d.cylinder("Scalloped tube", OUTER_RADIUS * 2, BODY_LENGTH)
lobes = s3d.at(s3d.cylinder("Lobe", LOBE_RADIUS * 2, BODY_LENGTH), on=s3d.ring(LOBE_COUNT, LOBE_PITCH_RADIUS, start=10, angle=160), z=0)
s3d.join(body, lobes)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, 0, BODY_LENGTH - BORE_DEPTH)))
s3d.chamfer(body, EDGE_CHAMFER, angle=30)
s3d.at(body, z=BODY_START)
