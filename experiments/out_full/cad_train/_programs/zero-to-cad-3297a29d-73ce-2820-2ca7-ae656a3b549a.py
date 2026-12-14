import sand3d as s3d

CUBE_SIZE = 30
FLANGE_WIDTH = 15
FLANGE_LENGTH = 40
THICKNESS = 10
HOLE_DIAMETER = 5
CHAMFER_SIZE = 2
RIB_WIDTH = 5
RIB_HEIGHT = 5
POCKET_MARGIN_FACTOR = 0.6
POCKET_DEPTH_FACTOR = 0.5

arm_offset = CUBE_SIZE / 2 + FLANGE_LENGTH / 2
pocket_width = CUBE_SIZE * POCKET_MARGIN_FACTOR
pocket_depth = THICKNESS * POCKET_DEPTH_FACTOR

plate = s3d.extrude("cross plate", s3d.rect(CUBE_SIZE, CUBE_SIZE), THICKNESS)
top_arm = s3d.at(s3d.box("top arm", FLANGE_WIDTH, FLANGE_LENGTH, THICKNESS), x=0, y=arm_offset)
bottom_arm = s3d.at(s3d.box("bottom arm", FLANGE_WIDTH, FLANGE_LENGTH, THICKNESS), x=0, y=-arm_offset)
right_arm = s3d.at(s3d.box("right arm", FLANGE_LENGTH, FLANGE_WIDTH, THICKNESS), x=arm_offset, y=0)
left_arm = s3d.at(s3d.box("left arm", FLANGE_LENGTH, FLANGE_WIDTH, THICKNESS), x=-arm_offset, y=0)
s3d.join(plate, top_arm, bottom_arm, right_arm, left_arm)
s3d.chamfer(plate, CHAMFER_SIZE, angle=1)
s3d.hole(plate, HOLE_DIAMETER, on=[(0, arm_offset), (0, -arm_offset), (arm_offset, 0), (-arm_offset, 0)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((-CUBE_SIZE / 2, -CUBE_SIZE / 2, 0)), s3d.Frame((-CUBE_SIZE / 2, CUBE_SIZE / 2, 0)), s3d.Frame((CUBE_SIZE / 2, -CUBE_SIZE / 2, 0)), s3d.Frame((CUBE_SIZE / 2, CUBE_SIZE / 2, 0))], z=THICKNESS)
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(pocket_width, pocket_width), depth=pocket_depth, on=plate.face("bottom"))