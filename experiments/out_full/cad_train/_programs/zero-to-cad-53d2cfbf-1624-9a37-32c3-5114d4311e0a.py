import sand3d as s3d
OVERALL_SPAN = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0
KNURL_PITCH = 5.0
KNURL_RADIUS = 1.0
KNURL_DEPTH = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 25.0
CHAMFER_DIST = 0.8
cross = s3d.extrude("Cross", s3d.rect(OVERALL_SPAN, ARM_WIDTH), THICKNESS)
arm = s3d.at(s3d.extrude("Arm", s3d.rect(OVERALL_SPAN, ARM_WIDTH), THICKNESS), rz=90)
s3d.join(cross, arm)
s3d.chamfer(cross, CHAMFER_DIST, edges="side")
s3d.pocket(cross, s3d.rect(SLOT_WIDTH, ARM_WIDTH), depth=SLOT_DEPTH, on=cross.face("top"))
s3d.hole(cross, HOLE_DIAMETER, depth=THICKNESS + 2 * CHAMFER_DIST, on=[(HOLE_OFFSET, 0), (-HOLE_OFFSET, 0)])