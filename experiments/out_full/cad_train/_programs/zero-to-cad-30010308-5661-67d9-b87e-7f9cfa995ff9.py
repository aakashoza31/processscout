import sand3d as s3d
import math
BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 5.0
RIM_OUTER_RADIUS = 40.0
RIM_INNER_RADIUS = 30.0
RIM_HEIGHT = 8.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.0
CSK_DIAMETER = 5.5
CSK_ANGLE = 90.0
HOLE_SPACING = 20.0
ROWS = 4
COLS = 5
base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
outer_rim = s3d.at(s3d.extrude("Outer rim", s3d.polygon(5, RIM_OUTER_RADIUS), RIM_HEIGHT), z=BASE_THICKNESS, rz=90)
inner_cut = s3d.at(s3d.extrude("Inner cut", s3d.polygon(5, RIM_INNER_RADIUS), RIM_HEIGHT), z=BASE_THICKNESS, rz=90)
s3d.join(base, outer_rim)
s3d.cut(base, inner_cut)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
s3d.hole(base, HOLE_DIAMETER, on=[(-10, -10), (0, -10), (10, -10), (-10, 10), (0, 10)], csk=(CSK_DIAMETER, CSK_ANGLE))