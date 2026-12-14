import sand3d as s3d

INNER_RADIUS = 8
TUBE_RADIUS = 15
TUBE_HEIGHT = 30
BASE_RADIUS = 30
BASE_HEIGHT = 5

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
tube = s3d.at(s3d.tube("tube", 2 * TUBE_RADIUS, 2 * INNER_RADIUS, TUBE_HEIGHT - BASE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, tube)