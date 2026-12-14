import sand3d as s3d
import math

PLATE_WIDTH = 50.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 3.0
CORNER_RADIUS = 4.0
POST_SPACING = 21.0
POST_RADIUS = 1.9
POST_HEIGHT = 9.0
DRAFT_ANGLE = 3.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_RADIUS), PLATE_THICKNESS)
posts = s3d.at(s3d.extrude("post", s3d.circle(POST_RADIUS * 2), POST_HEIGHT, taper=DRAFT_ANGLE), on=s3d.grid(2, 2, 2 * POST_SPACING, 2 * POST_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, posts)