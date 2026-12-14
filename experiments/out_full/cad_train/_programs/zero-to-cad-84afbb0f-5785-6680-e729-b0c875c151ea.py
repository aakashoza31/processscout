import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 100.0
SHELL_THICKNESS = 1.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
EDGE_CHAMFER = 0.2

half_w = PANEL_WIDTH / 2
half_h = PANEL_HEIGHT / 2
arc_center_y = ((half_h + 5) ** 2 - half_h ** 2 + half_w ** 2) / (2 * 5)
arc_radius = math.sqrt(half_w ** 2 + (arc_center_y - half_h) ** 2)
right_angle = math.degrees(math.atan2(half_h - arc_center_y, half_w)) % 360
left_angle = math.degrees(math.atan2(half_h - arc_center_y, -half_w)) % 360
profile = s3d.poly([(-half_w, -half_h), (half_w, -half_h), (half_w, half_h), s3d.arc(center=(0, arc_center_y), r=arc_radius, start=left_angle, end=right_angle), (-half_w, half_h)])
panel = s3d.extrude("Panel", profile, SHELL_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PANEL_HEIGHT - 20, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING).move(x=-6, z=-RIB_HEIGHT))
s3d.join(panel, ribs)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(6, 1, HOLE_SPACING).move(x=5), depth=RIB_HEIGHT + SHELL_THICKNESS + 2 * EDGE_CHAMFER)
s3d.chamfer(panel, EDGE_CHAMFER)