import sand3d as s3d

INNER_HALF = 762.5
WALL_THICKNESS = 50.0
OUTER_HALF = INNER_HALF + WALL_THICKNESS
HEIGHT = 2440.0
BOTTOM_CUT_HEIGHT = 2370.0
BOTTOM_THICKNESS = HEIGHT - BOTTOM_CUT_HEIGHT

container = s3d.extrude("ParametricSquareContainer", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), HEIGHT)
s3d.pocket(container, s3d.rect(2 * INNER_HALF, 2 * INNER_HALF), depth=HEIGHT - BOTTOM_THICKNESS, on=container.face("top"))