import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_LENGTH = 100.0
HOUSING_HEIGHT = 40.0
WALL_THICKNESS = 3.0
CORNER_RADIUS = 6.0
SHAFT_CLEARANCE_DIA = 30.0
MOUNT_HOLE_DIA = 8.0
MOUNT_ROWS = 2
MOUNT_COLS = 3
MOUNT_SPACING_X = 30.0
MOUNT_SPACING_Y = 25.0
EDGE_FILLET = 2.0

housing = s3d.box("Gear housing", OVERALL_WIDTH, OVERALL_LENGTH, HOUSING_HEIGHT)
cavity = s3d.at(s3d.box("Interior cavity", OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_LENGTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
housing = s3d.cut(housing, cavity)
s3d.hole(housing, SHAFT_CLEARANCE_DIA)
side_frames = [s3d.Frame((x, y, z), normal=(0, 1, 0), up=(0, 0, 1)) for y in (-OVERALL_LENGTH / 2, OVERALL_LENGTH / 2) for x in (-MOUNT_SPACING_X, 0, MOUNT_SPACING_X) for z in (HOUSING_HEIGHT / 2 - MOUNT_SPACING_Y / 2, HOUSING_HEIGHT / 2 + MOUNT_SPACING_Y / 2)]
s3d.hole(housing, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + 1, on=side_frames)
s3d.fillet(housing, EDGE_FILLET, edges="top")