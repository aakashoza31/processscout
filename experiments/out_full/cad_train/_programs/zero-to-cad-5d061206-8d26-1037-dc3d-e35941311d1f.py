import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
WALL_THICKNESS = 5.0
HOUSING_LENGTH = 70.0
BASE_FILLET_RADIUS = 3.0
BORE_DIAMETER = 20.0
SPLINE_COUNT = 6
SPLINE_HEIGHT = 4.0
SPLINE_WIDTH = 2.0
RIB_EXTENSION = WALL_THICKNESS * 0.4
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 7.0
SET_SCREW_DEPTH = 15.0
SET_SCREW_ANGLE = 45.0
COUNTERSINK_ANGLE = 82.0

housing = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_LENGTH)
bore = s3d.cylinder("bore cutter", BORE_DIAMETER, HOUSING_LENGTH - WALL_THICKNESS)
s3d.at(bore, z=0)
s3d.cut(housing, bore)
s3d.fillet(housing, BASE_FILLET_RADIUS, edges="bottom")

radial_center = BORE_DIAMETER / 2 + RIB_EXTENSION / 2
rib = s3d.box("internal spline rib", RIB_EXTENSION, SPLINE_WIDTH, SPLINE_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(SPLINE_COUNT, radial_center, start=SET_SCREW_ANGLE), z=HOUSING_LENGTH / 2 - SPLINE_HEIGHT / 2, rx=0)
s3d.join(housing, ribs)

screw_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
screw_frame = s3d.Frame((0, 0, HOUSING_LENGTH)).turn(rz=SET_SCREW_ANGLE).move(x=screw_radius, y=0)
s3d.hole(housing, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=screw_frame)
s3d.hole(housing, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=screw_frame, csk=(SET_SCREW_HEAD_DIAMETER, COUNTERSINK_ANGLE))