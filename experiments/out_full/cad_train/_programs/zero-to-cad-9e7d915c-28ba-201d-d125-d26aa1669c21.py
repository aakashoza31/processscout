import sand3d as s3d
import math

LINEAR_WIDTH = 50.0
DEPTH = 12.0
HEIGHT = 15.0
ARC_OUTER_DIAMETER = 80.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 15.0
BOSS_DEPTH = 6.0
CLEARANCE_HOLE_DIAMETER = 4.0
BOSS_OFFSET_X = 0.0
BOSS_OFFSET_Y = 6.0

arc_center_radius = ARC_OUTER_DIAMETER / 2 - DEPTH
arc_center_angle = math.degrees(math.acos((2 * arc_center_radius**2 - LINEAR_WIDTH**2) / (2 * arc_center_radius**2)))
arc_center_x = LINEAR_WIDTH / 2
arc_center_y = math.sqrt(arc_center_radius**2 - (LINEAR_WIDTH / 2)**2)
arc_start_angle = math.degrees(math.atan2(-arc_center_y, -arc_center_x))
arc_end_angle = arc_start_angle + arc_center_angle
arc_inner_radius = arc_center_radius - DEPTH / 2
arc_outer_radius = arc_center_radius + DEPTH / 2
center_y = -3.32
profile = s3d.poly([
    s3d.arc(center=(0, arc_center_y + center_y), r=arc_outer_radius, start=arc_start_angle, end=arc_end_angle),
    (arc_center_x + arc_inner_radius * math.cos(math.radians(arc_end_angle)) - LINEAR_WIDTH / 2, arc_center_y + arc_inner_radius * math.sin(math.radians(arc_end_angle)) + center_y),
    s3d.arc(center=(0, arc_center_y + center_y), r=arc_inner_radius, start=arc_end_angle, end=arc_start_angle),
    (arc_center_x + arc_outer_radius * math.cos(math.radians(arc_start_angle)) - LINEAR_WIDTH / 2, arc_center_y + arc_outer_radius * math.sin(math.radians(arc_start_angle)) + center_y),
])
bar = s3d.extrude("CurvedBar", profile, HEIGHT, both=True)
s3d.chamfer(bar, CHAMFER_DISTANCE, edges="side", angle=30)