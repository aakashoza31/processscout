import sand3d as s3d

OUTER_RADIUS_BASE = 40
BASE_HEIGHT = 20
CAVITY_RADIUS = 20
CAVITY_DEPTH = 12
SHOULDER_RADIUS = 30
SHOULDER_HEIGHT = 6
BOLT_HOLE_DIAMETER = 6
BOLT_HOLE_RADIUS = 30
BOLT_HOLE_COUNT = 4
CHAMFER_DISTANCE = 1
FILLET_RADIUS = 2
CUTTER_EXTRA_DEPTH = BASE_HEIGHT * 0.1

base = s3d.cylinder("Base", OUTER_RADIUS_BASE * 2, BASE_HEIGHT)
s3d.pocket(base, s3d.circle(SHOULDER_RADIUS * 2), depth=SHOULDER_HEIGHT, on=base.face("top"))
s3d.pocket(base, s3d.circle(CAVITY_RADIUS * 2), depth=CAVITY_DEPTH, on=base.face("top"))
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_HOLE_RADIUS))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.fillet(base, FILLET_RADIUS, edges="bottom")