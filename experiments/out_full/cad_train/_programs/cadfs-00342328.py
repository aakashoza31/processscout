import sand3d as s3d

OUTER_SIDE = 100.0
BASE_HEIGHT = 50.0
INNER_SIDE = 60.0
POCKET_DEPTH = 30.0
CORNER_INNER = 20.0
CORNER_CHAMFER = 2.0

base = s3d.extrude("part", s3d.rect(OUTER_SIDE, OUTER_SIDE, chamfer=CORNER_CHAMFER), BASE_HEIGHT)
s3d.pocket(base, s3d.rect(INNER_SIDE, INNER_SIDE), depth=POCKET_DEPTH)
corner_width = OUTER_SIDE / 2.0 - CORNER_INNER
corner_offset = CORNER_INNER + corner_width / 2.0
corner_tool = s3d.extrude("corner cutter", s3d.rect(corner_width, corner_width), POCKET_DEPTH + 2.0)
corner_tools = s3d.at(corner_tool, on=s3d.grid(2, 2, corner_offset * 2.0, corner_offset * 2.0), z=BASE_HEIGHT - POCKET_DEPTH - 1.0)
s3d.cut(base, corner_tools)