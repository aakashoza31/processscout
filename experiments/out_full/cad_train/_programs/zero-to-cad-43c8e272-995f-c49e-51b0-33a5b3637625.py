import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET_EDGE = 2.0
BASE_FILLET_BOTTOM = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 3.0
TRI_RADIUS = 15.0
TRI_HEIGHT = 10.0
TRI_FILLET = 0.5
HOLE_DIA = 4.0
CHAMFER_DIST = 0.8

base = s3d.box("Parametric_part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, BASE_FILLET_EDGE, edges="side")
s3d.fillet(base, BASE_FILLET_BOTTOM, edges="bottom")
rib_x = s3d.at(s3d.box("Rib_X", BASE_LENGTH - 10.0, RIB_THICKNESS, RIB_HEIGHT), z=BASE_THICKNESS)
rib_y = s3d.at(s3d.box("Rib_Y", RIB_THICKNESS, BASE_WIDTH - 10.0, RIB_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, rib_x, rib_y)
platform = s3d.at(s3d.extrude("Triangular_platform", s3d.polygon(3, TRI_RADIUS / 2.0), TRI_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT * 2.0, rz=90)
s3d.join(base, platform)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
triangle_holes = [(3.75, 6.5), (-7.5, 0.0), (3.75, -6.5)]
s3d.hole(base, HOLE_DIA, on=triangle_holes)
