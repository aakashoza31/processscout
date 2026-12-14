import sand3d as s3d

BASE_RADIUS = 50
BASE_THICKNESS = 10
POST_RADIUS = 5
POST_CIRCLE_RADIUS = 35
POST_HEIGHT = 25
POST_COUNT = 6

part = s3d.cylinder("Part", 2 * BASE_RADIUS, BASE_THICKNESS)
posts = s3d.at(s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT), on=s3d.ring(POST_COUNT, POST_CIRCLE_RADIUS, start=30).move(z=BASE_THICKNESS))
s3d.join(part, posts)