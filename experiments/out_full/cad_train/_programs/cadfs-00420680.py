import sand3d as s3d

LENGTH = 1380
WIDTH = 60
BASE_DEPTH = 3
GROOVE_WIDTH = 5
GROOVE_DEPTH = 1.5
CORNER_RADIUS = 2

base = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), BASE_DEPTH)
groove_tool = s3d.extrude("Groove cutter", s3d.rect(LENGTH + 2 * CORNER_RADIUS, GROOVE_WIDTH), GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, y=WIDTH / 2 - GROOVE_WIDTH / 2, z=BASE_DEPTH - GROOVE_DEPTH)
s3d.cut(base, groove_tool)