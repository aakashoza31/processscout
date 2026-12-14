import sand3d as s3d

OUTER_RADIUS = 38.32
NOTCH_RADIUS = 6.35
NOTCH_COUNT = 10
EXTRUSION_DEPTH = 25.4
BOOLEAN_MARGIN = 0.01
SEGMENTS = 128

body = s3d.cylinder("Scalloped disk", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
notch = s3d.cylinder("Notch", NOTCH_RADIUS * 2, EXTRUSION_DEPTH + 2 * BOOLEAN_MARGIN)
notch = s3d.at(notch, z=-BOOLEAN_MARGIN)
s3d.cut(body, s3d.at(notch, on=s3d.ring(NOTCH_COUNT, OUTER_RADIUS, start=90)))