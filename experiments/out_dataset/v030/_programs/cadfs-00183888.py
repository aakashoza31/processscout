import sand3d as s3d

PLATE_WIDTH = 50.0
PLATE_HEIGHT = 50.0
PLATE_DEPTH = 25.0
POST_RADIUS = 2.5
POST_SPACING_FROM_CENTER = 10.0
POST_HEIGHT = PLATE_DEPTH

plate = s3d.box("PlateWithPosts", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
posts = s3d.at(s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT), x=-POST_SPACING_FROM_CENTER, z=PLATE_DEPTH)
other_post = s3d.transform(s3d.copy(posts), mirror="x")
s3d.join(plate, posts, other_post)