import sand3d as s3d

INNER_RADIUS = 6.35
OUTER_RADIUS = 12.7
COLLAR_DEPTH = 3.175
BODY_DEPTH = 9.525
OVERLAP = 0.001
HEX_ROTATION = 23.77

collar = s3d.extrude("collar", s3d.circle(OUTER_RADIUS * 2), COLLAR_DEPTH)
body = s3d.extrude("body", s3d.polygon(6, OUTER_RADIUS * 2), BODY_DEPTH + OVERLAP)
body = s3d.at(body, rz=HEX_ROTATION, z=COLLAR_DEPTH - OVERLAP)
s3d.join(collar, body)
s3d.hole(collar, INNER_RADIUS * 2, depth=COLLAR_DEPTH + BODY_DEPTH + 2 * OVERLAP, on=(0, 0))