import sand3d as s3d

LENGTH = 60.0
WIDTH = 40.0
DEPTH = 40.0
CHAMFER_OFFSET = 10.0

body = s3d.box("Body", LENGTH, WIDTH, DEPTH)
bevel_tool = s3d.extrude("Bevel tool", s3d.poly([(LENGTH / 2 - CHAMFER_OFFSET, DEPTH), (LENGTH / 2, DEPTH - CHAMFER_OFFSET), (LENGTH / 2, DEPTH)]), WIDTH)
bevel_tool = s3d.at(bevel_tool, y=WIDTH / 2, rx=90)
s3d.cut(body, bevel_tool)