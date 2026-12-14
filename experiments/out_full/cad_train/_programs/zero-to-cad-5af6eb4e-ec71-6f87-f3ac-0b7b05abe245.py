import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS_STEP1 = 20.0
INNER_RADIUS_STEP2 = 30.0
STEP_HEIGHT = 10.0
RIM_HEIGHT = 8.0
TOTAL_HEIGHT = STEP_HEIGHT + RIM_HEIGHT
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 5.0
MOUNT_HOLE_COUNT = 4

part = s3d.extrude("Stepped mounting ring", s3d.circle(OUTER_RADIUS * 2), TOTAL_HEIGHT)
s3d.pocket(part, s3d.circle(INNER_RADIUS_STEP1 * 2), depth=STEP_HEIGHT, on=part.face("top").offset(-RIM_HEIGHT))
s3d.pocket(part, s3d.circle(INNER_RADIUS_STEP2 * 2), depth=RIM_HEIGHT, on=part.face("top"))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, OUTER_RADIUS - MOUNT_HOLE_OFFSET))
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)
s3d.fillet(part, FILLET_RADIUS, edges="top")