import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
THICKNESS = 12.0
TOOTH_COUNT = 22
TOOTH_HEIGHT = 8.0
FILLET_RADIUS = 0.8
CHAMFER_SIZE = 0.5
GROOVE_RADIUS = INNER_RADIUS + 5.0
GROOVE_DEPTH = 4.0

base_tooth_radius = OUTER_RADIUS - TOOTH_HEIGHT
angular_pitch = 360.0 / TOOTH_COUNT
tooth_angle = angular_pitch * 0.6
tooth_half_width = math.tan(math.radians(tooth_angle / 2.0)) * base_tooth_radius
arc_half_width = tooth_half_width * 0.8
arc_center_radius = (arc_half_width ** 2 + FILLET_RADIUS ** 2) / (2.0 * FILLET_RADIUS)
arc_center_x = OUTER_RADIUS + FILLET_RADIUS - arc_center_radius
arc_endpoint_angle = math.degrees(math.atan2(arc_half_width, OUTER_RADIUS - arc_center_x))

gear = s3d.cylinder("Gear", 2 * OUTER_RADIUS, THICKNESS)
tooth_profile = s3d.poly([
    (base_tooth_radius, -tooth_half_width),
    (OUTER_RADIUS, -arc_half_width),
    s3d.arc(center=(arc_center_x, 0), r=arc_center_radius, start=-arc_endpoint_angle, end=arc_endpoint_angle),
    (OUTER_RADIUS, arc_half_width),
    (base_tooth_radius, tooth_half_width),
])
tooth = s3d.extrude("Tooth", tooth_profile, THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0))
s3d.join(gear, teeth)
s3d.hole(gear, 2 * GROOVE_RADIUS, depth=GROOVE_DEPTH, on=gear.face("top"))