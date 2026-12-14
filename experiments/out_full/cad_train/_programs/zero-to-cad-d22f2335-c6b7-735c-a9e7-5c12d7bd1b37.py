import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_LEG_WIDTH = 12.0
FRAME_LEG_LENGTH_X = 50.0
FRAME_LEG_LENGTH_Y = 40.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 0.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS_VERTICAL = 2.0
FILLET_RADIUS_TOP = 1.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS_VERTICAL), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
arm_x = s3d.extrude("horizontal frame", s3d.rect(FRAME_LEG_LENGTH_X, FRAME_LEG_WIDTH, r=FILLET_RADIUS_TOP), FRAME_HEIGHT)
arm_y = s3d.extrude("vertical frame", s3d.rect(FRAME_LEG_WIDTH, FRAME_LEG_LENGTH_Y, r=FILLET_RADIUS_TOP), FRAME_HEIGHT)
frame = s3d.join(arm_x, arm_y)
frame = s3d.at(frame, z=BASE_THICKNESS)
base = s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING / 2).move(y=HOLE_OFFSET_Y))