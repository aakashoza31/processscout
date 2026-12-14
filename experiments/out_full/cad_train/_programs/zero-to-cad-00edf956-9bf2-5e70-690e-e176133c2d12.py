import sand3d as s3d

CYLINDER_HEIGHT = 2
CYLINDER_RADIUS = 5
BOX_WIDTH = 3
BOX_DEPTH = 3
BOX_HEIGHT = 3

cylinder = s3d.at(s3d.cylinder("cylinder", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), z=(BOX_HEIGHT - CYLINDER_HEIGHT) / 2)
box = s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.join(cylinder, box)