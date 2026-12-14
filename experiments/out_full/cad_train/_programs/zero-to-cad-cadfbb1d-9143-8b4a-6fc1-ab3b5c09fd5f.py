import sand3d as s3d
import math

PROFILE_HEIGHT = 60.0
PROFILE_THICKNESS = 5.0
SHOULDER_RADIUS = 8.0
ROLLED_EDGE_CHAMFER = 2.0
CENTRAL_BORE_DIAMETER = 15.0

bore_radius = CENTRAL_BORE_DIAMETER / 2
outer_start_x = bore_radius + PROFILE_THICKNESS
shoulder_start_x = outer_start_x - SHOULDER_RADIUS
vertical_height = PROFILE_HEIGHT - SHOULDER_RADIUS
arc_center_x = shoulder_start_x + 2
arc_center_z = vertical_height + 2
arc_radius = math.sqrt(40)
arc_start = math.degrees(math.atan2(vertical_height - arc_center_z, outer_start_x - arc_center_x))
arc_end = math.degrees(math.atan2(PROFILE_HEIGHT - arc_center_z, shoulder_start_x - arc_center_x))
profile = s3d.poly([
    (outer_start_x - ROLLED_EDGE_CHAMFER, 0),
    (outer_start_x, ROLLED_EDGE_CHAMFER),
    (outer_start_x, vertical_height),
    s3d.arc(center=(arc_center_x, arc_center_z), r=arc_radius, start=arc_start, end=arc_end),
    (shoulder_start_x, PROFILE_HEIGHT),
    (bore_radius, PROFILE_HEIGHT),
    (bore_radius, ROLLED_EDGE_CHAMFER),
    (bore_radius + ROLLED_EDGE_CHAMFER, 0),
])
s3d.revolve("Clip", profile)