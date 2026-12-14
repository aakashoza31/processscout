import sand3d as s3d
CYLINDER_HEIGHT = 5
CYLINDER_RADIUS = 2
BOX_WIDTH = 4
BOX_DEPTH = 4
BOX_HEIGHT = 2
cylinder = s3d.at(s3d.cylinder("cylinder", 2 * CYLINDER_RADIUS, CYLINDER_HEIGHT), z=-CYLINDER_HEIGHT / 2)
box = s3d.at(s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=1.5)
s3d.join(cylinder, box)