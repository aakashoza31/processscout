import sand3d as s3d

HALF_WIDTH = 17.7
HALF_HEIGHT = 8.5
CORNER_RADIUS = 3.0
WALL_THICKNESS = 1.0
LENGTH = 53.0
BOTTOM_THICKNESS = 1.0

body = s3d.extrude("Hollow rounded enclosure", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), LENGTH)
s3d.pocket(body, s3d.rect(2 * (HALF_WIDTH - WALL_THICKNESS), 2 * (HALF_HEIGHT - WALL_THICKNESS), r=CORNER_RADIUS), depth=LENGTH - BOTTOM_THICKNESS, on=body.face("top"))
