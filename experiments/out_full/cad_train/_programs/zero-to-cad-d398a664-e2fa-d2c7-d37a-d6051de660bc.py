import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
LENGTH = 100.0
WALL_THICKNESS = 5.0
GUIDE_RADIUS = 8.0
SPLIT_GAP = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
CHAMFER_SIZE = 1.0
housing = s3d.extrude("ActuatorHousing", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER_SIZE), LENGTH)
cavity = s3d.at(s3d.box("InnerCutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, LENGTH + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(housing, cavity)
s3d.hole(housing, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_SPACING_X / 2, -OUTER_HEIGHT / 2, HOLE_SPACING_Y / 2), normal=(0, -1, 0)), s3d.Frame((HOLE_SPACING_X / 2, -OUTER_HEIGHT / 2, HOLE_SPACING_Y / 2), normal=(0, -1, 0))])