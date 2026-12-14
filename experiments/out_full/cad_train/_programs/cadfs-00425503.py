import sand3d as s3d

BOX_WIDTH = 254.0
BOX_DEPTH = 127.0
BOX_HEIGHT = 254.0
CYLINDER_RADIUS = BOX_HEIGHT / 2.0
CYLINDER_DEPTH = 94.488

box = s3d.at(s3d.box("Rectangular extrusion", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), y=-CYLINDER_DEPTH / 2.0)
cylinder = s3d.at(s3d.cylinder("Circular extrusion", CYLINDER_RADIUS * 2, CYLINDER_DEPTH), y=BOX_DEPTH / 2.0 + CYLINDER_DEPTH / 2.0, z=BOX_HEIGHT / 2.0, rx=90)
