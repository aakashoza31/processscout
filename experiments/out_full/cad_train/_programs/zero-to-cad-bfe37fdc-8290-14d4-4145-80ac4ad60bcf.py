import sand3d as s3d

BASE_X = 60
BASE_Y = 30
BASE_Z = 80
POST_X = 20
POST_Y = 10
POST_Z = 80
HOLE_D = 4
HOLE_SPACING = 40

base = s3d.box("base", BASE_X, BASE_Y, BASE_Z)
post = s3d.at(s3d.box("post", POST_X, POST_Y, POST_Z), z=BASE_Z)
s3d.join(base, post)
s3d.hole(base, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING, 0))
s3d.hole(base, HOLE_D, on=(0, 0, BASE_Z + POST_Z))