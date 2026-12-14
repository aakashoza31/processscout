import sand3d as s3d

BASE_RADIUS = 30
BASE_HEIGHT = 20
BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
box = s3d.at(s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=-BOX_HEIGHT / 2)
s3d.join(base, box)