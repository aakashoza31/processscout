import sand3d as s3d

END_SPACING = 38.1
OUTER_RADIUS = 13.97
HOLE_RADIUS = 10.9982
EXTRUSION_DEPTH = 15.24
EXTRUSION_OFFSET = 25.4

body = s3d.extrude("body", s3d.slot(2 * (END_SPACING + OUTER_RADIUS), 2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(END_SPACING, 0), (0, 0), (-END_SPACING, 0)])
body = s3d.transform(body, rz=90)