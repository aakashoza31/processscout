import sand3d as s3d

TUBE_HEIGHT = 100.0
OUTER_WIDTH = 15.5
OUTER_DEPTH = 15.5
OUTER_RADIUS = 5.0
INNER_WIDTH = 9.5
INNER_DEPTH = 9.5
INNER_RADIUS = 2.0
BASE_WIDTH = 19.0
BASE_DEPTH = 19.0
BASE_RADIUS = 1.0
BASE_THICKNESS = 2.0

outer = s3d.extrude("tube", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=OUTER_RADIUS), TUBE_HEIGHT)
s3d.hole(outer, 1, depth=None) if False else None
inner_tool = s3d.at(s3d.extrude("inner tool", s3d.rect(INNER_WIDTH, INNER_DEPTH, r=INNER_RADIUS), TUBE_HEIGHT + 2.0), z=-1.0)
s3d.cut(outer, inner_tool)
base = s3d.at(s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_RADIUS), BASE_THICKNESS), z=-BASE_THICKNESS)
opening = s3d.at(s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_DEPTH, r=INNER_RADIUS), BASE_THICKNESS + 2.0), z=-BASE_THICKNESS - 1.0)
s3d.cut(base, opening)
s3d.join(outer, base)
