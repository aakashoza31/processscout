import sand3d as s3d
import math

BACK_WIDTH = 80
BACK_HEIGHT = 70
DEPTH = 12
FRONT_WIDTH = 80
FRONT_HEIGHT = 30
FRONT_ANGLE = -15
FRONT_HEIGHT_OFFSET = 0
THICKNESS = 12
CHAMFER = 0.8
RIB_COUNT = 5
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_START = 10
RIB_SPACING = 12
HOLE_DIAMETER = 5

front_rotation = -FRONT_ANGLE
front_angle_radians = math.radians(front_rotation)
back_section = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=s3d.Frame((0, -7.87, 34.7698), normal=(0, -1, 0), up=(0, 0, 1)))
front_frame = s3d.Frame((0, DEPTH - 7.87, 34.7698 + FRONT_HEIGHT_OFFSET), normal=(0, -math.cos(front_angle_radians), -math.sin(front_angle_radians)), up=(0, math.sin(front_angle_radians), -math.cos(front_angle_radians)))
front_section = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=front_frame)
bracket = s3d.loft("MotionBracket", back_section, front_section)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.Frame((0, DEPTH - 7.87, 34.7698), normal=(0, math.cos(front_angle_radians), math.sin(front_angle_radians))))
s3d.chamfer(bracket, CHAMFER, angle=20)