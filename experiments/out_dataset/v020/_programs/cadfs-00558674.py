import sand3d as s3d

HALF_STRAIGHT = 15
END_RADIUS = 5
HOLE_RADIUS = 2.24
EXTRUSION_DEPTH = 34

body = s3d.extrude("Capsule", s3d.slot(2 * HALF_STRAIGHT + 2 * END_RADIUS, 2 * END_RADIUS), EXTRUSION_DEPTH, both=True)
s3d.hole(body, 2 * HOLE_RADIUS, depth=EXTRUSION_DEPTH + 2, on=[(-HALF_STRAIGHT, 0), (HALF_STRAIGHT, 0)])