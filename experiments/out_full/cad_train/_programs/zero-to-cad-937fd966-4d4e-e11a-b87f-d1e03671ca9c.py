import sand3d as s3d

BASE_WIDTH = 60
BASE_HEIGHT = 30
ARC_RADIUS = 10
WALL_THICKNESS = 3
EXTRUDE_LENGTH = 15
HOLE_DIAMETER = 2
HOLE_SPACING_X = 8
HOLE_SPACING_Y = 8
HOLE_ROWS = 3
HOLE_COLS = 4
CHAMFER_SIZE = 0.5

profile = s3d.poly([(-BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, BASE_HEIGHT), (0, BASE_HEIGHT + ARC_RADIUS), (-BASE_WIDTH / 2, BASE_HEIGHT)])
body = s3d.extrude("ParametricSolid", profile, EXTRUDE_LENGTH)
body = s3d.transform(body, y=EXTRUDE_LENGTH / 2, rx=90)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")
side = s3d.Frame((BASE_WIDTH / 2, 0, BASE_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=side)
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)