import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
HEIGHT = 30.0
WALL = 3.0
FLANGE = 7.0
CHAMFER = 1.0
HOLE_DIA = 5.0
HOLE_SPACING = 10.0
HOLE_COUNT = 4
HOLE_OFFSET = 5.0

OUTER_WIDTH = WIDTH + 2 * FLANGE
OUTER_DEPTH = DEPTH + 2 * FLANGE
INNER_WIDTH = WIDTH - 2 * WALL
INNER_DEPTH = DEPTH - 2 * WALL

outer = s3d.extrude("ParametricShell", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, chamfer=CHAMFER), HEIGHT)
cavity = s3d.extrude("cavity tool", s3d.rect(INNER_WIDTH, INNER_DEPTH, chamfer=CHAMFER), HEIGHT, on=s3d.Frame((0, 0, WALL)))
s3d.cut(outer, cavity)
hole_frames = [s3d.Frame((OUTER_WIDTH / 2, y, HEIGHT / 2), normal=(1, 0, 0), up=(0, 1, 0)) for y in [-DEPTH / 2 + HOLE_OFFSET, -DEPTH / 2 + HOLE_OFFSET + HOLE_SPACING, -DEPTH / 2 + HOLE_OFFSET + 2 * HOLE_SPACING, -DEPTH / 2 + HOLE_OFFSET + 3 * HOLE_SPACING]]
s3d.hole(outer, HOLE_DIA, depth=FLANGE + 2 * WALL, on=hole_frames)