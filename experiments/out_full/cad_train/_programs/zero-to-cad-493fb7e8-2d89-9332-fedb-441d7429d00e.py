import sand3d as s3d
import math

RIB_WIDTH = 60.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 10.0
ARC_OFFSET = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0

arc_radius = 50.0
arc_center_y = -15.0
trim_angle = math.degrees(CHAMFER_DIST / arc_radius)
right_angle = math.degrees(math.atan2(40.0, 30.0)) + trim_angle
left_angle = 180.0 - right_angle

rib = s3d.extrude("Rib", s3d.poly([
    (-29.0, -17.5), (29.0, -17.5), (30.0, -16.5), (30.0, 6.5),
    s3d.arc(center=(0.0, -32.5), r=arc_radius, start=right_angle, end=left_angle),
    (-30.0, 6.5), (-30.0, -16.5)
]), RIB_THICKNESS)
s3d.hole(rib, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, -12.5), (HOLE_SPACING / 2, -12.5)])