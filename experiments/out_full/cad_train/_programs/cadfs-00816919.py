import sand3d as s3d

BODY_RADIUS = 14
BODY_THICKNESS = 12
BODY_START = 25
SCALLOP_RADIUS = 1.52
CENTER_HOLE_DIAMETER = 5

body = s3d.cylinder("Scalloped disk", BODY_RADIUS * 2, BODY_THICKNESS)
s3d.hole(body, SCALLOP_RADIUS * 2, on=s3d.ring(12, BODY_RADIUS, start=132))
s3d.hole(body, CENTER_HOLE_DIAMETER)