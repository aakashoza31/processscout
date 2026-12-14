import sand3d as s3d

BASE_RADIUS = 26.05
BASE_THICKNESS = 3
POST_RADIUS = 3
POST_HEIGHT = 10
SEGMENT_COUNT = 96

base = s3d.cylinder("DiskWithPost", BASE_RADIUS * 2, BASE_THICKNESS)
post = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, post)