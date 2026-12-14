import sand3d as s3d

WIDTH = 62.45
HEIGHT = 62.4586
BASE_DEPTH = 4
RAISED_DEPTH = 2.5
POST_HEIGHT = 10
POST_RADIUS = 2.9
POST_OFFSET = 6.025
OPPOSITE_POST_OFFSET = WIDTH - POST_OFFSET
RAISED_START = 21.08

body = s3d.box("body", WIDTH, HEIGHT, BASE_DEPTH)
raised_height = HEIGHT - RAISED_START
raised_center_y = RAISED_START + raised_height / 2 - HEIGHT / 2
raised = s3d.at(s3d.box("raised", WIDTH, raised_height, RAISED_DEPTH), y=raised_center_y, z=BASE_DEPTH)
s3d.join(body, raised)
posts = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT), on=s3d.grid(2, 2, OPPOSITE_POST_OFFSET - POST_OFFSET, HEIGHT - 2 * POST_OFFSET), z=BASE_DEPTH)
s3d.join(body, posts)