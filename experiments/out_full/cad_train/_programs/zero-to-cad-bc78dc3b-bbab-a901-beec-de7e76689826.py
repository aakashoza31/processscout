import sand3d as s3d
BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 5
RECT_WIDTH = 4
RECT_HEIGHT = 4
CUT_DEPTH = 5
part = s3d.box("part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER)
pocket_tool = s3d.extrude("side pocket tool", s3d.rect(RECT_WIDTH, RECT_HEIGHT), CUT_DEPTH)
pocket_tool = s3d.at(pocket_tool, x=BOX_WIDTH / 2 - CUT_DEPTH / 2, y=0, z=BOX_HEIGHT / 2, ry=90)
s3d.cut(part, pocket_tool)