import sand3d as s3d
import math

ARC_RADIUS = 11.4
ARC_END_X = 2.95
TAB_TOP_Y = 16.0
THICKNESS = 2.0
HOLE_DIAMETER = 6.3
ARC_END_Y = math.sqrt(ARC_RADIUS**2 - ARC_END_X**2)
LEFT_ANGLE = math.degrees(math.atan2(ARC_END_Y, -ARC_END_X))
RIGHT_ANGLE = math.degrees(math.atan2(ARC_END_Y, ARC_END_X))
plate = s3d.extrude("Plate", s3d.poly([
    s3d.arc(center=(0, 0), r=ARC_RADIUS, start=LEFT_ANGLE, end=RIGHT_ANGLE + 360),
    (ARC_END_X, TAB_TOP_Y),
    (-ARC_END_X, TAB_TOP_Y),
]), THICKNESS, both=True)
s3d.hole(plate, HOLE_DIAMETER)
s3d.at(plate, z=THICKNESS / 2)