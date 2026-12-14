import sand3d as s3d
import math

FIRST_MAJOR_RADIUS = 4.9
FIRST_MINOR_RADIUS = 3.95
SECOND_MAJOR_RADIUS = 5.25
SECOND_MINOR_RADIUS = 4.05
STEM_RADIUS = 3.0
COLLAR_SECTION_DEPTH = 10.0
STEM_DEPTH = 58.0
FIRST_MAJOR_AXIS_X = 0.998
FIRST_MAJOR_AXIS_Y = -0.0622

first_axis_angle = math.degrees(math.atan2(FIRST_MAJOR_AXIS_Y, FIRST_MAJOR_AXIS_X))
stem_bottom = s3d.at(s3d.circle(STEM_RADIUS * 2), on=s3d.Frame((0, 0, 0)))
first_bottom = s3d.at(s3d.ellipse(FIRST_MAJOR_RADIUS * 2, FIRST_MINOR_RADIUS * 2), on=s3d.Frame((0, 0, STEM_DEPTH)).turn(rz=first_axis_angle))
first_top = s3d.at(s3d.ellipse(FIRST_MAJOR_RADIUS * 2, FIRST_MINOR_RADIUS * 2), on=s3d.Frame((0, 0, STEM_DEPTH + COLLAR_SECTION_DEPTH)).turn(rz=first_axis_angle))
second_top = s3d.at(s3d.ellipse(SECOND_MAJOR_RADIUS * 2, SECOND_MINOR_RADIUS * 2), on=s3d.Frame((0, 0, STEM_DEPTH + 2 * COLLAR_SECTION_DEPTH)))
solid = s3d.loft("ParametricSolid", stem_bottom, first_bottom, first_top, second_top)