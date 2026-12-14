import sand3d as s3d

KNOB_TOTAL_HEIGHT = 30.0
KNOB_MAIN_RADIUS = 20.0
SHOULDER_RADIUS = 12.0
SHOULDER_HEIGHT = 8.0
SHAFT_RADIUS = 5.0
SET_SCREW_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 10.0
SLOT_DEPTH = 4.0

base = s3d.extrude("knob", s3d.circle(2 * KNOB_MAIN_RADIUS), SHOULDER_HEIGHT)
upper_height = KNOB_TOTAL_HEIGHT - SHOULDER_HEIGHT - CHAMFER_DISTANCE
upper = s3d.at(s3d.cylinder("shoulder", 2 * SHOULDER_RADIUS, upper_height), z=SHOULDER_HEIGHT)
top = s3d.at(s3d.cone("top bevel", 2 * SHOULDER_RADIUS, CHAMFER_DISTANCE, d2=2 * (SHOULDER_RADIUS - CHAMFER_DISTANCE)), z=KNOB_TOTAL_HEIGHT - CHAMFER_DISTANCE)
base = s3d.join(base, upper, top)
screw = s3d.cylinder("set screw cutter", 2 * SET_SCREW_RADIUS, KNOB_TOTAL_HEIGHT + 1)
screw = s3d.at(screw, x=-(KNOB_TOTAL_HEIGHT + 1)/2, y=SHOULDER_RADIUS-SET_SCREW_RADIUS-0.5, z=SHOULDER_HEIGHT/2, ry=90)
base = s3d.cut(base, screw)
