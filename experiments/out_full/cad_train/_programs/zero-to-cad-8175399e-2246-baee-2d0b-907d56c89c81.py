import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 8
BOX_HEIGHT = 4
CYLINDER_HEIGHT = 4
CYLINDER_RADIUS = 5

box = s3d.box("Box", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cylinder = s3d.at(s3d.cylinder("Cylinder", 2 * CYLINDER_RADIUS, CYLINDER_HEIGHT), z=(BOX_HEIGHT - CYLINDER_HEIGHT) / 2)
s3d.join(box, cylinder)
