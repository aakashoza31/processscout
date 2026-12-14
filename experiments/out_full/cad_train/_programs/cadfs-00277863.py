import sand3d as s3d

WIDTH = 30.0
HEIGHT = 30.0
DEPTH = 30.0
CUT_DEPTH = 10.0
CUT_UPPER_OFFSET = 10.0
CUT_LOWER_OFFSET = 20.0
CUT_MID_HEIGHT = 15.0

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
tool = s3d.extrude("CutTool", s3d.poly([(0, CUT_LOWER_OFFSET), (0, DEPTH), (CUT_MID_HEIGHT, DEPTH), (CUT_MID_HEIGHT, CUT_UPPER_OFFSET)]), CUT_DEPTH)
tool = s3d.at(tool, x=-WIDTH / 2, y=0, z=0, rx=90, rz=90)
s3d.cut(body, tool)