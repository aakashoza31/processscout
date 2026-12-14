import sand3d as s3d
HALF_BASE = 10
ARM_HALF_WIDTH = 8.5
ARM_REACH = 40
BASE_DEPTH = 20
ARM_DEPTH_POSITIVE = 18.5
ARM_DEPTH_NEGATIVE = 1.5
TOWER_DEPTH = 30

base = s3d.at(s3d.box("Base", 2 * HALF_BASE, 2 * HALF_BASE, BASE_DEPTH), z=TOWER_DEPTH)
negative_x_arm = s3d.at(s3d.box("NegativeXArm", ARM_REACH - HALF_BASE, 2 * ARM_HALF_WIDTH, ARM_DEPTH_POSITIVE + ARM_DEPTH_NEGATIVE), x=-(ARM_REACH + HALF_BASE) / 2, z=TOWER_DEPTH - ARM_DEPTH_NEGATIVE)
negative_y_arm = s3d.at(s3d.box("NegativeYArm", 2 * ARM_HALF_WIDTH, ARM_REACH - HALF_BASE, ARM_DEPTH_POSITIVE + ARM_DEPTH_NEGATIVE), y=-(ARM_REACH + HALF_BASE) / 2, z=TOWER_DEPTH - ARM_DEPTH_NEGATIVE)
top_tower = s3d.at(s3d.box("TopTower", 2 * ARM_HALF_WIDTH, 2 * ARM_HALF_WIDTH, TOWER_DEPTH), z=BASE_DEPTH + TOWER_DEPTH)
bottom_tower = s3d.box("BottomTower", 2 * ARM_HALF_WIDTH, 2 * ARM_HALF_WIDTH, TOWER_DEPTH)
s3d.join(base, negative_x_arm, negative_y_arm, top_tower, bottom_tower)