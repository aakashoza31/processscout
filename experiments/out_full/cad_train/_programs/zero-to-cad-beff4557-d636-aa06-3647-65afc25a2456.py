import sand3d as s3d

CAP_OUTER_RADIUS = 40.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_LEN = 1.0
KNURL_COUNT = 30
KNURL_PROFILE_WIDTH = 2.0
KNURL_PROFILE_DEPTH = 1.5
KNURL_HEIGHT = 8.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 20.0

cap = s3d.cylinder("Cap", 2 * CAP_OUTER_RADIUS, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity cutter", 2 * (CAP_OUTER_RADIUS - WALL_THICKNESS), CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.chamfer(cap, CHAMFER_LEN, edges="top", angle=30)
s3d.fillet(cap, FILLET_RADIUS, edges="top")
ridges = s3d.at(s3d.cylinder("Knurl ridge", KNURL_PROFILE_WIDTH, KNURL_PROFILE_DEPTH), on=s3d.ring(KNURL_COUNT, CAP_OUTER_RADIUS - WALL_THICKNESS / 2), z=CAP_HEIGHT - WALL_THICKNESS / 2)
s3d.join(cap, ridges)
s3d.hole(cap, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=cap.face("top"))