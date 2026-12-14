import sand3d as s3d

MAX_LENGTH = 80.0
SHOULDER_LEN = 10.0
TRANSITION_LEN = 12.0
PIN_LEN = 20.0
BODY_DIA_MIN = 20.0
BODY_DIA_MAX = 30.0
PIN_DIA_BASE = 6.0
PIN_DIA_TIP = 2.0
THROUGH_HOLE_DIA = 8.0
CORNER_CHAMFER = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 40.0

body = s3d.cone("Base chamfer", BODY_DIA_MIN - 2 * CORNER_CHAMFER, CORNER_CHAMFER, d2=BODY_DIA_MIN)
shoulder = s3d.at(s3d.cylinder("Shoulder", BODY_DIA_MIN, SHOULDER_LEN - CORNER_CHAMFER), z=CORNER_CHAMFER)
upper_transition = s3d.at(s3d.cone("Transition", 2 * TRANSITION_LEN, BODY_DIA_MAX / 2, d2=BODY_DIA_MIN), z=SHOULDER_LEN)
main_body = s3d.at(s3d.cylinder("Main body", BODY_DIA_MAX, MAX_LENGTH - SHOULDER_LEN - TRANSITION_LEN - PIN_LEN), z=SHOULDER_LEN + TRANSITION_LEN)
pin = s3d.at(s3d.cone("Pin", 2 * PIN_LEN, PIN_DIA_TIP / 2, d2=PIN_DIA_BASE), z=MAX_LENGTH - PIN_LEN)
s3d.join(body, shoulder, upper_transition, main_body, pin)
s3d.hole(body, THROUGH_HOLE_DIA)
side_tool = s3d.at(s3d.cylinder("Side mounting cutter", MOUNT_HOLE_DIA, BODY_DIA_MAX + 10), x=0, y=BODY_DIA_MAX / 2, z=SHOULDER_LEN + TRANSITION_LEN + (MAX_LENGTH - SHOULDER_LEN - TRANSITION_LEN - PIN_LEN) / 2, ry=90)
s3d.cut(body, side_tool, s3d.transform(s3d.copy(side_tool), mirror="y"))