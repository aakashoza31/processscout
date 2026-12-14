import sand3d as s3d

LENGTH = 80
WIDTH = 60
HEIGHT = 30
WALL_THICKNESS = 5
POCKET_LENGTH = 40
POCKET_WIDTH = 30
POCKET_DEPTH = 20
FILLET_RADIUS = 4
CHAMFER_DIST = 2
HOLE_DIAMETER = 8
HOLE_SPACING = 20
RIB_WIDTH = 5
RIB_LENGTH = 20
RIB_HEIGHT = 5

housing = s3d.extrude("housing", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), HEIGHT)
cavity_length = LENGTH - 2 * WALL_THICKNESS
cavity_width = WIDTH - 2 * WALL_THICKNESS
cavity_depth = HEIGHT - WALL_THICKNESS
cavity = s3d.extrude("cavity", s3d.rect(cavity_length, cavity_width, r=FILLET_RADIUS), cavity_depth + WALL_THICKNESS)
cavity = s3d.at(cavity, z=HEIGHT - cavity_depth - WALL_THICKNESS)
s3d.cut(housing, cavity)

pocket = s3d.extrude("front pocket", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH + WALL_THICKNESS, both=True)
pocket = s3d.at(pocket, on=s3d.Frame((0, WIDTH / 2 - (POCKET_DEPTH + WALL_THICKNESS) / 2, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(housing, pocket)

s3d.hole(housing, HOLE_DIAMETER, on=[s3d.Frame((LENGTH / 2, HOLE_SPACING / 2, HEIGHT), normal=(1, 0, 0)), s3d.Frame((LENGTH / 2, -HOLE_SPACING / 2, HEIGHT), normal=(1, 0, 0))])