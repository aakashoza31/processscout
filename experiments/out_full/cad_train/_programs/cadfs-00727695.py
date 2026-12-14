import sand3d as s3d
OUTER_HALF_WIDTH = 19.05
WALL_THICKNESS = 3.175
INNER_HALF_WIDTH = OUTER_HALF_WIDTH - WALL_THICKNESS
HEIGHT = 63.5
BASE_OFFSET = 25.4
HOLE_RADIUS = 3.175
HOLE_CUT_DEPTH = 25.4
SEGMENTS = 64
body = s3d.extrude("Tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), HEIGHT)
interior = s3d.extrude("interior", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), HEIGHT + 2)
s3d.at(interior, z=-1)
s3d.cut(body, interior)
hole_tool = s3d.cylinder("side hole tool", 2 * HOLE_RADIUS, HOLE_CUT_DEPTH)
s3d.at(hole_tool, x=0, y=-OUTER_HALF_WIDTH + HOLE_CUT_DEPTH / 2, z=HEIGHT / 2, rx=90)
s3d.cut(body, hole_tool)