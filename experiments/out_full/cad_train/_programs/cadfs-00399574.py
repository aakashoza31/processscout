import sand3d as s3d

SIDE = 100
CORNER_WIDTH = 50 - 41.5
BODY_DEPTH = 100
CORNER_DEPTH = 113.5
OFFSET = 25

body = s3d.at(s3d.box("Solid", SIDE, SIDE, BODY_DEPTH), z=OFFSET - BODY_DEPTH / 2 + (CORNER_DEPTH / 2 - OFFSET))
posts = s3d.at(s3d.box("corner post", CORNER_WIDTH, CORNER_WIDTH, CORNER_DEPTH), on=s3d.grid(2, 2, SIDE - CORNER_WIDTH, SIDE - CORNER_WIDTH), z=0)
s3d.join(body, posts)