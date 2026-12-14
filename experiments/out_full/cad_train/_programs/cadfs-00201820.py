import sand3d as s3d
import math

CIRCLE_RADIUS = 16.5
EXTRUSION_DEPTH = 10.0
FILLET_RADIUS = 4.0
LEFT_X = -15.16
LEFT_Y = -6.52
RIGHT_X = 15.16
RIGHT_Y = -6.52
APEX_X = 0.0
APEX_Y = -37.34

LEFT_ANGLE = math.degrees(math.atan2(LEFT_Y, LEFT_X))
RIGHT_ANGLE = math.degrees(math.atan2(RIGHT_Y, RIGHT_X))
Y_SHIFT = - (APEX_Y + CIRCLE_RADIUS) / 2
outline = s3d.poly([(APEX_X, APEX_Y + Y_SHIFT), s3d.arc(center=(0, Y_SHIFT), r=CIRCLE_RADIUS, start=LEFT_ANGLE, end=RIGHT_ANGLE - 360)])
part = s3d.extrude("ParametricTeardrop", outline, EXTRUSION_DEPTH)
