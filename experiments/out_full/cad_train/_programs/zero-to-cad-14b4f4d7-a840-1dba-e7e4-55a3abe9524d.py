import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_THICKNESS = 8.0
FRAME_HEIGHT = 12.0
HOLE_RADIUS = 2.0
CHAMFER_SIZE = 1.0
OFFSET_X1 = 24.0
OFFSET_Y1 = 12.0
OFFSET_X2 = 12.0
OFFSET_Y2 = 24.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
vertical_arm = s3d.at(s3d.box("vertical arm", FRAME_THICKNESS, BASE_LENGTH, FRAME_HEIGHT), z=BASE_THICKNESS)
horizontal_arm = s3d.at(s3d.box("horizontal arm", BASE_WIDTH, FRAME_THICKNESS, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, vertical_arm, horizontal_arm)
upper_pattern = s3d.grid(2, 2, 2 * OFFSET_X1, 2 * OFFSET_Y1, on=base.face("top"))
lower_pattern = s3d.grid(2, 2, 2 * OFFSET_X2, 2 * OFFSET_Y2, on=base.face("top"))
s3d.hole(base, 2 * HOLE_RADIUS, on=upper_pattern)
s3d.hole(base, 2 * HOLE_RADIUS, on=lower_pattern)