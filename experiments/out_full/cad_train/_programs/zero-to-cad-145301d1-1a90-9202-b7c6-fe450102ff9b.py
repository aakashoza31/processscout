import sand3d as s3d

TOTAL_SPAN = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
CENTRAL_HOLE_DIA = 20.0
COUNTERBORE_DIA = 30.0
COUNTERBORE_DEPTH = 5.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_OFFSET = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0

base = s3d.extrude("cross plate", s3d.rect(TOTAL_SPAN, ARM_WIDTH), THICKNESS)
other_arm = s3d.extrude("cross arm", s3d.rect(ARM_WIDTH, TOTAL_SPAN), THICKNESS)
s3d.join(base, other_arm)
s3d.fillet(base, FILLET_RADIUS, edges="side")
rib_x = s3d.at(s3d.extrude("horizontal rib", s3d.rect(TOTAL_SPAN, RIB_WIDTH), RIB_HEIGHT), z=-RIB_HEIGHT)
rib_y = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_WIDTH, TOTAL_SPAN), RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib_x, rib_y)
s3d.hole(base, CENTRAL_HOLE_DIA, depth=THICKNESS+RIB_HEIGHT+2.0)
s3d.hole(base, MOUNT_HOLE_DIA, depth=THICKNESS+RIB_HEIGHT+2.0, on=[(TOTAL_SPAN/2-MOUNT_OFFSET,0),(-TOTAL_SPAN/2+MOUNT_OFFSET,0),(0,TOTAL_SPAN/2-MOUNT_OFFSET),(0,-TOTAL_SPAN/2+MOUNT_OFFSET)])
s3d.pocket(base, s3d.circle(COUNTERBORE_DIA), depth=COUNTERBORE_DEPTH, on=s3d.Frame((0,0,0)))