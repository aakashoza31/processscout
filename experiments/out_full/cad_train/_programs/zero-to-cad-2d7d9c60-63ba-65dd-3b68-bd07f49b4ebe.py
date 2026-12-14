import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 8
BOX_HEIGHT = 2
CYLINDER_RADIUS = 3
CYLINDER_HEIGHT = 2
CYLINDER_SEGMENTS = 128

result = s3d.box("result", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cyl = s3d.at(s3d.cylinder("cyl", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT), z=1)
s3d.join(result, cyl)
