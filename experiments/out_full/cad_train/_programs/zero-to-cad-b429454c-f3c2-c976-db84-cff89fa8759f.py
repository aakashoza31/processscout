import sand3d as s3d

BOX_LENGTH = 2
BOX_WIDTH = 1
BOX_HEIGHT = 1
CYLINDER_HEIGHT = 1
CYLINDER_DIAMETER = 2

box = s3d.box("box", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cylinder = s3d.at(s3d.cylinder("cylinder", CYLINDER_DIAMETER, CYLINDER_HEIGHT), z=(BOX_HEIGHT-CYLINDER_HEIGHT)/2)
s3d.join(box, cylinder)