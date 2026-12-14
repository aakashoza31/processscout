import sand3d as s3d

PLATE_WIDTH = 10
PLATE_DEPTH = 10
PLATE_HEIGHT = 2
BOX_WIDTH = 5
BOX_DEPTH = 5
BOX_HEIGHT = 3

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT), z=BOX_HEIGHT / 2)
box = s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.join(plate, box)