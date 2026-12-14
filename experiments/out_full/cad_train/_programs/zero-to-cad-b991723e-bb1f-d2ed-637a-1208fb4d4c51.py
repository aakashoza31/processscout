import sand3d as s3d
OUTER_RADIUS = 35.0
CLAMP_LENGTH = 60.0
SHOULDER_HEIGHT = 15.0
BODY_THICKNESS = 8.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 30.0
CHAMFER_SIZE = 1.0
HOLE_RADIUS = 3.0
HOLE_SPACING = 40.0
RIB_HEIGHT = 10.0
FILLET_RADIUS = 0.8

body = s3d.cylinder("Clamp body", 2 * OUTER_RADIUS, CLAMP_LENGTH)
cavity = s3d.at(s3d.cylinder("Enclosed shell cavity", 2 * (OUTER_RADIUS - BODY_THICKNESS), CLAMP_LENGTH - 2 * BODY_THICKNESS), z=BODY_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
s3d.pocket(body, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH + BODY_THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.at(s3d.cylinder("Inner rib", BODY_THICKNESS / 2, RIB_HEIGHT), x=OUTER_RADIUS - BODY_THICKNESS / 2, z=CLAMP_LENGTH - SHOULDER_HEIGHT - RIB_HEIGHT)
s3d.join(body, rib)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")