import sand3d as s3d

OUTER_WIDTH = 20
OUTER_DEPTH = 40
OUTER_HEIGHT = 40

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.cut(body, s3d.at(s3d.box("Opening", OUTER_WIDTH, 20, 20), z=10))