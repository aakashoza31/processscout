import sand3d as s3d

OUTER_WIDTH = 63.5
OUTER_HEIGHT = 63.5
WALL_THICKNESS = 3.0
DEPTH = 960

tube = s3d.extrude("RectangularTube", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(tube, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), depth=DEPTH, on=tube.face("top"))