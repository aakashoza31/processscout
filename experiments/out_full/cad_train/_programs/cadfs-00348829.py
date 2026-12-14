import sand3d as s3d

BASE_HALF = 50
BASE_THICKNESS = 5
POST_HEIGHT = 80
CORNER_LEG = 10
WALL = 5
INNER_OFFSET = CORNER_LEG - WALL

base = s3d.box("CornerFrame", 2 * BASE_HALF, 2 * BASE_HALF, BASE_THICKNESS)
profile = s3d.poly([(BASE_HALF - CORNER_LEG, BASE_HALF), (BASE_HALF, BASE_HALF), (BASE_HALF, BASE_HALF - CORNER_LEG), (BASE_HALF - WALL, BASE_HALF - CORNER_LEG), (BASE_HALF - WALL, BASE_HALF - WALL), (BASE_HALF - CORNER_LEG, BASE_HALF - WALL)])
post = s3d.extrude("Post", profile, POST_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
posts = [s3d.at(s3d.copy(post), rz=angle) for angle in (0, 90, 180, 270)]
s3d.delete(post)
s3d.join(base, posts)
