import sand3d as s3d

OVERALL_DIAMETER = 60.0
HEIGHT = 25.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 6.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
HOLE_COLS = 2

body = s3d.cylinder("Body", OVERALL_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("InteriorCavity", OVERALL_DIAMETER - WALL_THICKNESS * 2, HEIGHT - WALL_THICKNESS * 2), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.at(s3d.box("GrooveCutter", WALL_THICKNESS * 2, GROOVE_WIDTH, HEIGHT * 0.6), x=OVERALL_DIAMETER / 2)
s3d.cut(body, groove)
side = s3d.Frame((0, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_ROWS, HOLE_COLS, HOLE_SPACING, HOLE_SPACING, on=side))
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
