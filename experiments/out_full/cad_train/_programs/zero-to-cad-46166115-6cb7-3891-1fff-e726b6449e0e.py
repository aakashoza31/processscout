import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
LENGTH = 80.0
WALL_THICKNESS = 5.0

housing = s3d.extrude("Housing", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH)
opening = s3d.extrude("opening", s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), LENGTH)
s3d.cut(housing, opening)
s3d.chamfer(housing, 1.0, edges="all")