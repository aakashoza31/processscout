import sand3d as s3d
OVERALL_LENGTH = 80
OVERALL_HEIGHT = 50
OVERALL_THICKNESS = 8
WALL_THICKNESS = 2
POCKET_WIDTH = 30
POCKET_DEPTH = 5
POCKET_HEIGHT = 15
HOLE_DIAMETER = 6
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 25
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
FILLET_RADIUS = 0.5
part = s3d.extrude("Part", s3d.poly([(-4, 0), (-4, 50), (4, 50), (4, 2), (-2, 2), (-2, 0)]), OVERALL_LENGTH, on=s3d.Frame((0, 40, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((-4, -24, 25), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES_Y, 0, HOLE_SPACING_Y).move(z=OVERALL_HEIGHT))
s3d.chamfer(part, FILLET_RADIUS, edges="top")