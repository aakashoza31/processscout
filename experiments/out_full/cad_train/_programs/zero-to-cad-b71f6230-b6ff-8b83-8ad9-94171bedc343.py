import sand3d as s3d

RADIUS = 5
CYLINDER_HEIGHT = 10
BOX_WIDTH = 8
BOX_DEPTH = 8
BOX_HEIGHT = 10
BOX_CENTER_Z = 5

cyl = s3d.cylinder("cylinder", RADIUS * 2, CYLINDER_HEIGHT)
box = s3d.at(s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=BOX_CENTER_Z - BOX_HEIGHT / 2)
s3d.join(cyl, box)