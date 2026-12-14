import sand3d as s3d

LENGTH = 317.5
WIDTH = 165.1
HEIGHT = 203.2
POST_DIAMETER = 10.0
POST_HEIGHT = 12.7
POST_X = 139.7
POST_Y = 62.0

body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
posts = s3d.at(s3d.cylinder("post", POST_DIAMETER, POST_HEIGHT), x=-POST_X, y=POST_Y, z=HEIGHT)
other_post = s3d.at(s3d.cylinder("post", POST_DIAMETER, POST_HEIGHT), x=POST_X, y=POST_Y, z=HEIGHT)
s3d.join(body, posts, other_post)