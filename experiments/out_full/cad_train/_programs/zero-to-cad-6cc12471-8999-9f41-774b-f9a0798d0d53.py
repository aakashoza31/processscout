import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 6.0
BASE_CORNER_RADIUS = 4.0
BASE_SLOT_WIDTH = 10.0
BASE_SLOT_LENGTH = 12.0
BASE_HOLE_DIAMETER = 5.0
BASE_HOLE_OFFSET_Y = 8.0
ARM_REVOLVE_RADIUS = 30.0
ARM_PROFILE_HEIGHT = 45.0
ARM_PROFILE_BOTTOM_WIDTH = 12.0
ARM_PROFILE_TOP_WIDTH = 6.0
ARM_WALL_THICKNESS = 3.0
ARM_CHAMFER = 1.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = int(ARM_PROFILE_HEIGHT // HOLE_SPACING)

plate = s3d.extrude("BasePlate", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
s3d.hole(plate, BASE_HOLE_DIAMETER, on=(0, BASE_HOLE_OFFSET_Y))
s3d.pocket(plate, s3d.rect(BASE_SLOT_WIDTH, BASE_SLOT_LENGTH), depth=BASE_THICKNESS)

arm_outer_radius = ARM_PROFILE_BOTTOM_WIDTH / 2 + ARM_WALL_THICKNESS
arm_inner_radius = ARM_PROFILE_TOP_WIDTH / 2
arm_top_outer_radius = arm_outer_radius - ARM_CHAMFER
arm_top_inner_radius = arm_inner_radius + ARM_CHAMFER
arm = s3d.revolve("Arm", [(arm_inner_radius, 0), (arm_outer_radius, 0), (arm_outer_radius, ARM_PROFILE_HEIGHT - ARM_CHAMFER), (arm_top_outer_radius, ARM_PROFILE_HEIGHT), (arm_top_inner_radius, ARM_PROFILE_HEIGHT), (arm_inner_radius, ARM_PROFILE_HEIGHT - ARM_CHAMFER)])
arm = s3d.at(arm, z=BASE_THICKNESS)
s3d.join(plate, arm)
s3d.hole(plate, HOLE_DIAMETER, depth=ARM_WALL_THICKNESS * 2, on=s3d.ring(HOLE_COUNT, ARM_REVOLVE_RADIUS - ARM_WALL_THICKNESS / 2).move(z=BASE_THICKNESS + HOLE_SPACING / 2 + ARM_WALL_THICKNESS))