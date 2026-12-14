import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
CURVATURE_RADIUS = 60.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_ALONG = 60.0
CHAMFER_SIZE = 0.3
RIB_HEIGHT = 4.0
RIB_WIDTH = 12.0
RIB_LENGTH = 30.0
POCKET_DEPTH = 5.0

arc_mid_x = CURVATURE_RADIUS / 2
arc_mid_z = CURVATURE_RADIUS / 2
circle_center_x = ARM_LENGTH / 2
circle_center_z = (arc_mid_x**2 + arc_mid_z**2 - circle_center_x**2) / (2 * arc_mid_z)
arc_radius = math.sqrt(circle_center_x**2 + circle_center_z**2)
start_angle = math.atan2(-circle_center_z, -circle_center_x)
middle_angle = math.atan2(arc_mid_z - circle_center_z, arc_mid_x - circle_center_x)
end_angle = math.atan2(-circle_center_z, ARM_LENGTH - circle_center_x)
while middle_angle > start_angle:
    middle_angle -= 2 * math.pi
while end_angle > middle_angle:
    end_angle -= 2 * math.pi
arm_path = s3d.arc(center=(circle_center_x, circle_center_z), r=arc_radius, start=math.degrees(start_angle), end=math.degrees(end_angle))
lever = s3d.transform(s3d.sweep("Lever", s3d.rect(ARM_WIDTH, ARM_THICKNESS), arm_path), rx=90)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=ARM_LENGTH + RIB_LENGTH / 2 - 0.2, z=ARM_THICKNESS / 2 + RIB_HEIGHT / 2)
s3d.join(lever, rib)
s3d.hole(lever, HOLE_DIAMETER, on=(HOLE_OFFSET_ALONG - ARM_LENGTH / 2, 0))
pocket_x = ARM_WIDTH / 4
pocket_z = ARM_THICKNESS / 2 - POCKET_DEPTH / 2
pocket_tool = s3d.at(s3d.box("PocketTool", POCKET_DEPTH, ARM_THICKNESS / 4, POCKET_DEPTH), x=pocket_x, z=pocket_z)
s3d.cut(lever, pocket_tool)
s3d.transform(lever, x=-ARM_LENGTH / 2)