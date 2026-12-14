import sand3d as s3d

BOX_WIDTH = 5
BOX_DEPTH = 5
BOX_HEIGHT = 2
CYLINDER_RADIUS = 2
CYLINDER_HEIGHT = 3
CYLINDER_SEGMENTS = 128

box = s3d.at(s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=0)
cyl = s3d.at(s3d.cylinder("cyl", 2 * CYLINDER_RADIUS, CYLINDER_HEIGHT), z=1)
s3d.join(box, cyl)
