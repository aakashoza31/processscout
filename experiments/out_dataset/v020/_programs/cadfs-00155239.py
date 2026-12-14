import sand3d as s3d

BASE_RADIUS = 32.5
BASE_THICKNESS = 2.5
WALL_HALF_WIDTH = 30.0
WALL_HALF_DEPTH = 7.38
PILLAR_INNER_X = 20.0
LOWER_WALL_HEIGHT = 11.0
PILLAR_EXTRA_HEIGHT = 20.0
HOLE_X = 24.5
HOLE_Z = (17.5, 29.5)
HOLE_RADIUS = 2.25
HOLE_CUT_DEPTH = 25.4

WALL_WIDTH = 2.0 * WALL_HALF_WIDTH
WALL_DEPTH = 2.0 * WALL_HALF_DEPTH
PILLAR_WIDTH = WALL_HALF_WIDTH - PILLAR_INNER_X
LOWER_WALL_TOP = BASE_THICKNESS + LOWER_WALL_HEIGHT
PILLAR_TOP = LOWER_WALL_TOP + PILLAR_EXTRA_HEIGHT

base = s3d.cylinder("base", 2.0 * BASE_RADIUS, BASE_THICKNESS)
wall = s3d.at(s3d.box("lower wall", WALL_WIDTH, WALL_DEPTH, LOWER_WALL_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, wall)

pillar_center_x = (WALL_HALF_WIDTH + PILLAR_INNER_X) / 2.0
left_pillar = s3d.at(s3d.box("pillar", PILLAR_WIDTH, WALL_DEPTH, PILLAR_EXTRA_HEIGHT), x=-pillar_center_x, z=LOWER_WALL_TOP)
right_pillar = s3d.at(s3d.box("pillar", PILLAR_WIDTH, WALL_DEPTH, PILLAR_EXTRA_HEIGHT), x=pillar_center_x, z=LOWER_WALL_TOP)
s3d.join(base, left_pillar, right_pillar)

hole_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0)) for x in (-HOLE_X, HOLE_X) for z in HOLE_Z]
s3d.hole(base, 2.0 * HOLE_RADIUS, on=hole_frames)
