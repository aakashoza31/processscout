import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
CHAMFER_SIZE = 1

section = s3d.extrude("ChamferedBox", s3d.rect(BOX_WIDTH, BOX_HEIGHT, chamfer=CHAMFER_SIZE), BOX_DEPTH)
s3d.at(section, x=0, y=BOX_DEPTH / 2, z=BOX_HEIGHT / 2, rx=90)