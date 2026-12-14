import sand3d as s3d

BOX_WIDTH = 30
BOX_DEPTH = 30
BOX_HEIGHT = 10
CYLINDER_RADIUS = 10
CYLINDER_HEIGHT = 10
CYLINDER_BASE_Z = 0

box = s3d.at(s3d.box("Result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=BOX_HEIGHT / 2)
cylinder = s3d.at(s3d.cylinder("cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), z=BOX_HEIGHT + CYLINDER_BASE_Z)
s3d.join(box, cylinder)
