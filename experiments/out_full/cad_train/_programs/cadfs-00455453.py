import sand3d as s3d
OUTER_WIDTH = 300.0
INNER_WIDTH = 240.0
FRAME_WIDTH = (OUTER_WIDTH - INNER_WIDTH) / 2.0
BASE_DEPTH = 30.0
POST_HEIGHT = 240.0
POST_TOTAL_HEIGHT = BASE_DEPTH + POST_HEIGHT
POST_OFFSET = OUTER_WIDTH / 2.0 - FRAME_WIDTH / 2.0
frame = s3d.extrude("frame", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), BASE_DEPTH)
opening_tool = s3d.extrude("opening tool", s3d.rect(INNER_WIDTH, INNER_WIDTH), BASE_DEPTH * 2)
opening_tool = s3d.at(opening_tool, z=-BASE_DEPTH / 2)
s3d.cut(frame, opening_tool)
post = s3d.box("post", FRAME_WIDTH, FRAME_WIDTH, POST_TOTAL_HEIGHT)
posts = s3d.at(post, on=s3d.grid(2, 2, POST_OFFSET * 2, POST_OFFSET * 2))
s3d.join(frame, posts)