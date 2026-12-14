import sand3d as s3d
BOX_LENGTH = 20
BOX_WIDTH = 10
BOX_HEIGHT = 2
CYLINDER_RADIUS = 5
CYLINDER_HEIGHT = 2

box = s3d.box("Result", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cylinder = s3d.at(s3d.cylinder("cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), z=BOX_HEIGHT / 2)
s3d.join(box, cylinder)
