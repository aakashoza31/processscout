import sand3d as s3d

OVERALL_LENGTH = 80
OVERALL_WIDTH = 30
BASE_THICKNESS = 5
ARM_HEIGHT = 40
WALL_THICKNESS = 2
GAP_BETWEEN_WALLS = 3
ARM_SECTION_WIDTH = 2 * WALL_THICKNESS + GAP_BETWEEN_WALLS
CORNER_RADIUS = 3
COUNTERSINK_FLAT_DIA = 2.5
COUNTERSINK_DIA = 4
COUNTERSINK_DEPTH = 2
MOUNT_HOLE_DIA = 3
MOUNT_OFFSET = 10
CHAMFER_SIZE = 0.5

base = s3d.extrude("Base", s3d.rect(OVERALL_LENGTH, OVERALL_WIDTH, r=CORNER_RADIUS), BASE_THICKNESS)
arm_center_x = OVERALL_LENGTH / 2 - ARM_SECTION_WIDTH / 2
arm_center_y = OVERALL_WIDTH / 2
arm_y_min = arm_center_y - ARM_HEIGHT / 2
arm_y_max = arm_center_y + ARM_HEIGHT / 2
left_wall_x_min = arm_center_x - ARM_SECTION_WIDTH / 2
left_wall_x_max = left_wall_x_min + WALL_THICKNESS
right_wall_x_min = left_wall_x_max + GAP_BETWEEN_WALLS
right_wall_x_max = right_wall_x_min + WALL_THICKNESS
left_wall = s3d.at(s3d.extrude("Left wall", s3d.rect(WALL_THICKNESS, ARM_HEIGHT, chamfer=CHAMFER_SIZE), BASE_THICKNESS), x=(left_wall_x_min + left_wall_x_max)/2, y=arm_center_y)
right_wall = s3d.at(s3d.extrude("Right wall", s3d.rect(WALL_THICKNESS, ARM_HEIGHT, chamfer=CHAMFER_SIZE), BASE_THICKNESS), x=(right_wall_x_min + right_wall_x_max)/2, y=arm_center_y)
s3d.join(base, left_wall, right_wall)
internal_gap_center_y = OVERALL_WIDTH / 2 + WALL_THICKNESS
internal_gap_height = ARM_HEIGHT - 2 * WALL_THICKNESS
internal_gap_x_min = arm_center_x - GAP_BETWEEN_WALLS / 2
internal_gap_x_max = arm_center_x + GAP_BETWEEN_WALLS / 2
gap_tool = s3d.at(s3d.extrude("Internal gap", s3d.rect(GAP_BETWEEN_WALLS, internal_gap_height), BASE_THICKNESS + 0.1), x=arm_center_x, y=internal_gap_center_y, z=-0.05)
s3d.cut(base, gap_tool)
s3d.hole(base, COUNTERSINK_FLAT_DIA, on=[(-OVERALL_LENGTH/4, -OVERALL_WIDTH/4)], csk=(COUNTERSINK_DIA, 90))
mount_pattern_length = OVERALL_LENGTH - 2 * MOUNT_OFFSET
mount_pattern_width = OVERALL_WIDTH - 2 * MOUNT_OFFSET
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, mount_pattern_length, mount_pattern_width))