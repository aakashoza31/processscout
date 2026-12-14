import sand3d as s3d

BOX_WIDTH = 2
BOX_DEPTH = 2
BOX_HEIGHT = 1
CYLINDER_RADIUS = 1
CYLINDER_HEIGHT = 1

box = s3d.box("result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
cylinder = s3d.at(s3d.cylinder("cyl", 2 * CYLINDER_RADIUS, CYLINDER_HEIGHT), z=CYLINDER_HEIGHT / 2)
s3d.join(box, cylinder)