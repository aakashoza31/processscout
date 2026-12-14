import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
TUBE_LENGTH = 100.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_SPACING = 20.0

outline = [(-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH, 0), (0, OUTER_HEIGHT), (-OUTER_WIDTH, 0)]
outer = s3d.extrude("HollowTube", s3d.poly(outline, chamfer=CHAMFER_SIZE), TUBE_LENGTH)
cavity_profile = s3d.offset(s3d.poly(outline, chamfer=CHAMFER_SIZE), -WALL_THICKNESS)
cavity = s3d.at(s3d.extrude("InternalCavity", cavity_profile, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.pocket(outer, s3d.circle(HOLE_DIAMETER), depth=WALL_THICKNESS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=-10, z=TUBE_LENGTH))