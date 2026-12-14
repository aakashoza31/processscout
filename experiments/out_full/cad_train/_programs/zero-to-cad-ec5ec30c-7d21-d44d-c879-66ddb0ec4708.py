import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 20.0
RIB_WIDTH = 60.0
RIB_HEIGHT = 30.0
NOTCH_WIDTH = 10.0
EXTRUDE_LENGTH = 100.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 5.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

section = s3d.poly([(-35, 0), (-35, BASE_HEIGHT), (-25, BASE_HEIGHT), (-25, RIB_HEIGHT), (35, RIB_HEIGHT), (35, 0)])
part = s3d.extrude("Part", section, EXTRUDE_LENGTH, on=s3d.Frame((0, 50, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
s3d.fillet(part, FILLET_RADIUS, edges="bottom")