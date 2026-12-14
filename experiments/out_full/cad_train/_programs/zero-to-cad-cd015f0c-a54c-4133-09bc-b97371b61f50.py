import sand3d as s3d

OUTER_DIAMETER = 80.0
DISC_THICKNESS = 8.0
SHROUD_HEIGHT = 30.0
SHELL_THICKNESS = 3.0
BOSS_RADIUS = 12.0
HOLE_WIDTH = 6
HOLE_HEIGHT = 6
TOTAL_HEIGHT = DISC_THICKNESS + SHROUD_HEIGHT
SHROUD_OUTER_DIAMETER = OUTER_DIAMETER + 2 * SHELL_THICKNESS

result = s3d.cylinder("shroud", SHROUD_OUTER_DIAMETER, TOTAL_HEIGHT)
interior = s3d.at(s3d.cylinder("interior cutter", OUTER_DIAMETER, SHROUD_HEIGHT), z=DISC_THICKNESS)
result = s3d.cut(result, interior)
boss = s3d.cylinder("central boss", 2 * BOSS_RADIUS, TOTAL_HEIGHT)
result = s3d.join(result, boss)
hole_tool = s3d.at(s3d.box("square hole cutter", HOLE_WIDTH, HOLE_HEIGHT, SHROUD_HEIGHT), z=DISC_THICKNESS)
result = s3d.cut(result, hole_tool)