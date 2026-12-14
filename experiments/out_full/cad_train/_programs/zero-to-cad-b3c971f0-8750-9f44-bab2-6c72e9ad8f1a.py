import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 20.0
LIP_HEIGHT = 4.0
INNER_DIAMETER = 60.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 15.0
CHAMFER_DISTANCE = 2.0
DOVETAIL_SLOT_WIDTH = 12.0
DOVETAIL_SLOT_DEPTH = 6.0
DOVETAIL_ANGLE = 45.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0
RIB_COUNT = 4

base_height = CAP_HEIGHT - LIP_HEIGHT
upper_straight_height = LIP_HEIGHT - CHAMFER_DISTANCE
upper_radius = INNER_DIAMETER / 2
top_radius = upper_radius - CHAMFER_DISTANCE

cap = s3d.cylinder("Cap", OUTER_DIAMETER, base_height)
upper = s3d.at(s3d.cylinder("Upper straight section", INNER_DIAMETER, upper_straight_height), z=base_height)
s3d.join(cap, upper)
chamfer = s3d.at(s3d.cone("Top chamfer", INNER_DIAMETER, CHAMFER_DISTANCE, d2=top_radius * 2), z=base_height + upper_straight_height)
s3d.join(cap, chamfer)
s3d.hole(cap, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=cap.face("top"))
s3d.pocket(cap, s3d.rect(DOVETAIL_SLOT_WIDTH, CAP_HEIGHT), depth=DOVETAIL_SLOT_DEPTH, on=cap.face("top"))
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))