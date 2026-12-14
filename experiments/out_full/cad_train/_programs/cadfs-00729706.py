import sand3d as s3d

SIDE_LENGTH = 35.0
WALL_HEIGHT = 15.0
WALL_THICKNESS = 2.0
CORNER_RADIUS = 2.0

body = s3d.extrude("rounded box", s3d.rect(SIDE_LENGTH, SIDE_LENGTH, r=CORNER_RADIUS), WALL_HEIGHT)
s3d.pocket(body, s3d.rect(SIDE_LENGTH - 2 * WALL_THICKNESS, SIDE_LENGTH - 2 * WALL_THICKNESS, r=CORNER_RADIUS), depth=WALL_HEIGHT - WALL_THICKNESS)
bottom_opening = s3d.extrude("bottom opening", s3d.rect(SIDE_LENGTH - 2 * WALL_THICKNESS, SIDE_LENGTH - 2 * WALL_THICKNESS, r=CORNER_RADIUS), WALL_THICKNESS)
s3d.cut(body, bottom_opening)