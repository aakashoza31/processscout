import sand3d as s3d

BASE_HALF_WIDTH = 29.21
BASE_HALF_DEPTH = 22.86
BASE_THICKNESS = 3.81
WALL_THICKNESS = 5.08
WALL_HEIGHT = 38.1
HOLE_X = 14.224
HOLE_Y_FRONT = -10.668
HOLE_Y_BACK = 17.78
HOLE_RADIUS = 1.905
GUSSET_INNER_OFFSET = 5.08
GUSSET_Y_START = 3.81
GUSSET_Y_END = 13.97
GUSSET_HEIGHT = 10.16
EPSILON = 0.02

base = s3d.box("base", 2 * BASE_HALF_WIDTH, 2 * BASE_HALF_DEPTH, BASE_THICKNESS)
wall = s3d.at(s3d.box("wall", 2 * BASE_HALF_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=-BASE_HALF_DEPTH + WALL_THICKNESS / 2, z=BASE_THICKNESS)
profile = s3d.poly([(GUSSET_Y_START, 0), (GUSSET_Y_END, 0), (GUSSET_Y_START, GUSSET_HEIGHT)])
right = s3d.extrude("gusset", profile, 2 * GUSSET_INNER_OFFSET, both=True, on=s3d.Frame((BASE_HALF_WIDTH - GUSSET_INNER_OFFSET, 0, BASE_THICKNESS - EPSILON), normal=(1, 0, 0), up=(0, 0, 1)))
left = s3d.transform(s3d.copy(right), mirror="x")
s3d.join(base, right, left)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=HOLE_Y_BACK))
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=HOLE_Y_FRONT))