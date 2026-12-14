import sand3d as s3d

OUTER_RADIUS = 175
SCALLOP_RADIUS = 45
CENTER_RADIUS = OUTER_RADIUS
SCALLOP_COUNT = 6
EXTRUSION_DEPTH = 1060
OFFSET_DISTANCE = 25

body = s3d.extrude("Scalloped extrusion", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
cutter = s3d.at(s3d.cylinder("scallop cutter", 2 * SCALLOP_RADIUS, EXTRUSION_DEPTH + 2), z=-1)
cutters = s3d.at(cutter, on=s3d.ring(SCALLOP_COUNT, CENTER_RADIUS, start=90))
s3d.cut(body, cutters)