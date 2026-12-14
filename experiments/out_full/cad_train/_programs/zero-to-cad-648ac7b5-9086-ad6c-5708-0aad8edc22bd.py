import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
OFFSET_X = 5
OFFSET_Y = 5
OFFSET_Z = 0

first = s3d.box("Union", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
second = s3d.at(s3d.box("second", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), x=OFFSET_X, y=OFFSET_Y, z=OFFSET_Z)
s3d.join(first, second)