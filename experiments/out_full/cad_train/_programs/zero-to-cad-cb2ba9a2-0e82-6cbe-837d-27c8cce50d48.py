import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BASE_THICKNESS = 8.0
STEP_HEIGHT = 12.0
STEP_WIDTH = 40.0
STEP_DEPTH = 30.0
SHAFT_HOLE_DIAMETER = 12.0
SHAFT_HOLE_OFFSET = 20.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0

base = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
step_y_min = BRACKET_HEIGHT / 2 - STEP_DEPTH
step = s3d.at(s3d.extrude("Step", s3d.rect(STEP_WIDTH, STEP_DEPTH, chamfer=CHAMFER_DISTANCE), STEP_HEIGHT), y=step_y_min + STEP_DEPTH / 2, z=BASE_THICKNESS)
rib_y_min = -BRACKET_HEIGHT / 2 + 5.0
rib = s3d.at(s3d.extrude("Reinforcement_Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), BASE_THICKNESS), y=rib_y_min + RIB_HEIGHT / 2)
s3d.join(base, step, rib)
shaft_hole_y = step_y_min + BRACKET_HEIGHT / 2 - SHAFT_HOLE_OFFSET
mount_hole_y = -BRACKET_HEIGHT / 2 + MOUNT_HOLE_OFFSET_Y
s3d.hole(base, SHAFT_HOLE_DIAMETER, on=[(0, shaft_hole_y)])
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=mount_hole_y))