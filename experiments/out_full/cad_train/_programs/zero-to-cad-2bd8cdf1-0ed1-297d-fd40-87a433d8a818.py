import sand3d as s3d

ARM_LENGTH = 30.0
ARM_WIDTH = 15.0
THICKNESS = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_COUNT_PER_ARM = 2
TAP_DEPTH = 5.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIA = 8.0
CENTRAL_CAVITY_DIA = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0

OVERALL_ARM_SPAN = 2 * ARM_LENGTH + ARM_WIDTH
HALF_ARM_SPAN = OVERALL_ARM_SPAN / 2
TOTAL_SPAN = (HOLE_COUNT_PER_ARM - 1) * HOLE_SPACING
START_OFFSET = ARM_WIDTH / 2 + TOTAL_SPAN / 2

horizontal = s3d.box("horizontal arm", OVERALL_ARM_SPAN, ARM_WIDTH, THICKNESS)
vertical = s3d.box("vertical arm", ARM_WIDTH, OVERALL_ARM_SPAN, THICKNESS)
base = s3d.join(horizontal, vertical)
s3d.hole(base, CENTRAL_CAVITY_DIA)

x_end_frames = [s3d.Frame((HALF_ARM_SPAN, 0, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((-HALF_ARM_SPAN, 0, THICKNESS / 2), normal=(-1, 0, 0))]
y_end_frames = [s3d.Frame((0, HALF_ARM_SPAN, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((0, -HALF_ARM_SPAN, THICKNESS / 2), normal=(0, -1, 0))]
s3d.hole(base, HOLE_DIAMETER, depth=TAP_DEPTH, on=[frame.move(x=-START_OFFSET) for frame in x_end_frames + y_end_frames])
s3d.hole(base, HOLE_DIAMETER, depth=TAP_DEPTH, on=[frame.move(x=-START_OFFSET + HOLE_SPACING) for frame in x_end_frames + y_end_frames])

s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
x_rib_positive = s3d.at(s3d.box("x rib positive", RIB_THICKNESS, ARM_LENGTH, RIB_HEIGHT), x=ARM_LENGTH / 2)
x_rib_negative = s3d.at(s3d.box("x rib negative", RIB_THICKNESS, ARM_LENGTH, RIB_HEIGHT), x=-ARM_LENGTH / 2)
y_rib_positive = s3d.at(s3d.box("y rib positive", ARM_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=ARM_LENGTH / 2)
y_rib_negative = s3d.at(s3d.box("y rib negative", ARM_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=-ARM_LENGTH / 2)
s3d.join(base, [x_rib_positive, x_rib_negative, y_rib_positive, y_rib_negative])