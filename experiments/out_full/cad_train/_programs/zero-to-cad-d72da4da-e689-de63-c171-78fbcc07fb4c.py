import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_WIDTH = 20.0
WALL_THICKNESS = 5.0

rail = s3d.extrude("rail", s3d.rect(RAIL_WIDTH, RAIL_HEIGHT), RAIL_LENGTH)
core = s3d.box("core", RAIL_WIDTH - 2 * WALL_THICKNESS, RAIL_HEIGHT - WALL_THICKNESS, RAIL_LENGTH)
rail = s3d.cut(rail, core)