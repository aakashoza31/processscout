import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 120.0
PLATE_DEPTH = 120.0
EXTRUSION_OFFSET = 25.0
CUT_DEPTH = 28.0
CUT_OFFSET = 25.0
CUT_WIDTH = 41.05 - (-75.77)
CUT_HEIGHT = 117.26

body = s3d.box("Part", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
cutter = s3d.box("Cutout", CUT_DEPTH, CUT_WIDTH, CUT_HEIGHT)
cutter = s3d.at(cutter, x=CUT_OFFSET + CUT_DEPTH / 2 - PLATE_WIDTH / 2, y=(41.05 + (-75.77)) / 2 - ((-78.95 + 41.05) / 2), z=0)
s3d.cut(body, cutter)
