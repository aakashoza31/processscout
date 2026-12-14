import sand3d as s3d
OUTER_WIDTH = 60
INNER_WIDTH = 55
LENGTH = 500
LARGE_HOLE_RADIUS = 8.5
SMALL_HOLE_RADIUS = 5.15
WALL_THICKNESS = (OUTER_WIDTH - INNER_WIDTH) / 2
HOLE_DEPTH = WALL_THICKNESS + 2
HOLE_POSITIONS = [210, 130]

outer = s3d.extrude("Square tube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), LENGTH)
inner = s3d.at(s3d.extrude("Interior", s3d.rect(INNER_WIDTH, INNER_WIDTH), LENGTH + 2), z=-1)
s3d.cut(outer, inner)
large_x = [s3d.Frame((OUTER_WIDTH / 2, 0, z), normal=(-1, 0, 0)) for z in HOLE_POSITIONS]
large_y = [s3d.Frame((0, -OUTER_WIDTH / 2, z), normal=(0, 1, 0)) for z in HOLE_POSITIONS]
small_x = [s3d.Frame((-OUTER_WIDTH / 2, 0, z), normal=(1, 0, 0)) for z in HOLE_POSITIONS]
small_y = [s3d.Frame((0, OUTER_WIDTH / 2, z), normal=(0, -1, 0)) for z in HOLE_POSITIONS]
s3d.hole(outer, 2 * LARGE_HOLE_RADIUS, depth=HOLE_DEPTH, on=large_x)
s3d.hole(outer, 2 * LARGE_HOLE_RADIUS, depth=HOLE_DEPTH, on=large_y)
s3d.hole(outer, 2 * SMALL_HOLE_RADIUS, depth=HOLE_DEPTH, on=small_x)
s3d.hole(outer, 2 * SMALL_HOLE_RADIUS, depth=HOLE_DEPTH, on=small_y)