import sand3d as s3d

HALF_LENGTH = 4500
FRONT_DEPTH = 2500
REAR_DEPTH = 2500
HIGH_DEPTH = 4200
LOW_DEPTH = 2200
RIGHT_WALL = 100
LEFT_WALL = 50
SLOT1_X0 = 688.87
SLOT1_X1 = 1557.72
SLOT2_X0 = 3042.01
SLOT2_X1 = 3983.27
SLOT_Z0 = 1038.41
SLOT1_Z1 = 1814.16
SLOT2_Z1 = 1862.72
SLOT_DEPTH = 25

base = s3d.at(s3d.box("lower_section", HALF_LENGTH, FRONT_DEPTH, LOW_DEPTH), x=HALF_LENGTH / 2, y=-FRONT_DEPTH / 2)
right_bottom = s3d.at(s3d.box("right_bottom", HALF_LENGTH, REAR_DEPTH, RIGHT_WALL), x=HALF_LENGTH / 2, y=REAR_DEPTH / 2)
right_outer = s3d.at(s3d.box("right_outer_wall", RIGHT_WALL, REAR_DEPTH, HIGH_DEPTH), x=RIGHT_WALL / 2, y=REAR_DEPTH / 2)
right_end = s3d.at(s3d.box("right_end_wall", RIGHT_WALL, REAR_DEPTH, HIGH_DEPTH), x=HALF_LENGTH - RIGHT_WALL / 2, y=REAR_DEPTH / 2)
right_back = s3d.at(s3d.box("right_back_wall", HALF_LENGTH, RIGHT_WALL, HIGH_DEPTH), x=HALF_LENGTH / 2, y=REAR_DEPTH - RIGHT_WALL / 2)
left_bottom = s3d.at(s3d.box("left_bottom", HALF_LENGTH, REAR_DEPTH, LEFT_WALL), x=-HALF_LENGTH / 2, y=REAR_DEPTH / 2)
left_outer = s3d.at(s3d.box("left_outer_wall", LEFT_WALL, REAR_DEPTH, LOW_DEPTH), x=-HALF_LENGTH + LEFT_WALL / 2, y=REAR_DEPTH / 2)
left_inner = s3d.at(s3d.box("left_inner_wall", LEFT_WALL, REAR_DEPTH, LOW_DEPTH), x=-LEFT_WALL / 2, y=REAR_DEPTH / 2)
left_back = s3d.at(s3d.box("left_back_wall", HALF_LENGTH, LEFT_WALL, LOW_DEPTH), x=-HALF_LENGTH / 2, y=REAR_DEPTH - LEFT_WALL / 2)
base = s3d.join(base, right_bottom, right_outer, right_end, right_back, left_bottom, left_outer, left_inner, left_back)

slot1 = s3d.at(s3d.box("front_recess_1_tool", SLOT1_X1 - SLOT1_X0, SLOT_DEPTH, SLOT1_Z1 - SLOT_Z0), x=(SLOT1_X0 + SLOT1_X1) / 2, y=-FRONT_DEPTH + SLOT_DEPTH / 2, z=(SLOT_Z0 + SLOT1_Z1) / 2)
slot2 = s3d.at(s3d.box("front_recess_2_tool", SLOT2_X1 - SLOT2_X0, SLOT_DEPTH, SLOT2_Z1 - SLOT_Z0), x=(SLOT2_X0 + SLOT2_X1) / 2, y=-FRONT_DEPTH + SLOT_DEPTH / 2, z=(SLOT_Z0 + SLOT2_Z1) / 2)
s3d.cut(base, slot1, slot2)