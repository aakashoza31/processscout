import sand3d as s3d

WIDTH = 38.1
BASE_HEIGHT = 12.7
DEPTH = 25.4
WALL_WIDTH = 6.35
WALL_HEIGHT = 19.05

base = s3d.box("Base", WIDTH, BASE_HEIGHT, DEPTH)
base = s3d.at(base, y=-DEPTH / 2)
upper_left = s3d.box("Upper left", WIDTH / 2, BASE_HEIGHT, DEPTH - BASE_HEIGHT)
upper_left = s3d.at(upper_left, x=-WIDTH / 4, y=-DEPTH / 2, z=BASE_HEIGHT)
upright = s3d.box("Upright", WALL_WIDTH, DEPTH, WALL_HEIGHT)
upright = s3d.at(upright, x=WALL_WIDTH / 2, y=DEPTH / 4, z=0)
s3d.join(base, upper_left, upright)