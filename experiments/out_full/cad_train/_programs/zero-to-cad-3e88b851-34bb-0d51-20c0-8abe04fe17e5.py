import sand3d as s3d
import math

LINEAR_WIDTH = 60.0
DEPTH = 12.0
HEIGHT = 20.0
ARC_OUTER_DIAMETER = 90.0
CHAMFER_SIZE = 1.0

arc_center_radius = (ARC_OUTER_DIAMETER - DEPTH) / 2
arc_center_y = -math.sqrt(arc_center_radius**2 - (LINEAR_WIDTH / 2)**2)
inner_radius = arc_center_radius - DEPTH / 2
outer_radius = arc_center_radius + DEPTH / 2
start_angle = math.degrees(math.atan2(-arc_center_y, -LINEAR_WIDTH / 2))
end_angle = math.degrees(math.atan2(-arc_center_y, LINEAR_WIDTH / 2))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=outer_radius, start=end_angle, end=start_angle),
    s3d.arc(center=(0, 0), r=inner_radius, start=start_angle, end=end_angle),
])
band = s3d.extrude("Curved swept band", profile, HEIGHT)
s3d.chamfer(band, CHAMFER_SIZE, edges="side")