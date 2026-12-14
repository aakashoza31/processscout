import sand3d as s3d

CENTER_OFFSET = 17.5
OUTER_RADIUS = 5.0
HOLE_RADIUS = 3.5
DEPTH = 5.0

body = s3d.extrude("CapsuleBody", s3d.slot(2 * CENTER_OFFSET + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-CENTER_OFFSET, 0), (CENTER_OFFSET, 0)])