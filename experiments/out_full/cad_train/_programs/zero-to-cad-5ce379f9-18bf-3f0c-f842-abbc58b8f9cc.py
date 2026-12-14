import sand3d as s3d
import math

OVERALL_LENGTH = 80
SHAFT_DIAMETER = 20
TIP_LENGTH = 10
TIP_RADIUS = 8
TIP_FILLET_RADIUS = 2
POCKET_START = 30
POCKET_DEPTH = 15
POCKET_RADIUS = 6

shaft_radius = SHAFT_DIAMETER / 2
cone_start_z = OVERALL_LENGTH - TIP_LENGTH
cone_slope = (TIP_RADIUS - shaft_radius) / TIP_LENGTH
fillet_center_z = OVERALL_LENGTH - TIP_FILLET_RADIUS
fillet_center_r = TIP_RADIUS - TIP_FILLET_RADIUS * math.sqrt(1 + cone_slope * cone_slope) - cone_slope * (fillet_center_z - OVERALL_LENGTH)
cone_normal_r = 1 / math.sqrt(1 + cone_slope * cone_slope)
cone_normal_z = -cone_slope / math.sqrt(1 + cone_slope * cone_slope)
cone_tangent_r = fillet_center_r + TIP_FILLET_RADIUS * cone_normal_r
cone_tangent_z = fillet_center_z + TIP_FILLET_RADIUS * cone_normal_z
fillet_start_angle = math.degrees(math.atan2(cone_tangent_z - fillet_center_z, cone_tangent_r - fillet_center_r))
fillet_end_angle = 90

profile = s3d.poly([
    (0, 0),
    (shaft_radius, 0),
    (shaft_radius, POCKET_START),
    (POCKET_RADIUS, POCKET_START),
    (POCKET_RADIUS, POCKET_START + POCKET_DEPTH),
    (shaft_radius, POCKET_START + POCKET_DEPTH),
    (shaft_radius, cone_start_z),
    (cone_tangent_r, cone_tangent_z),
    s3d.arc(center=(fillet_center_r, fillet_center_z), r=TIP_FILLET_RADIUS, start=fillet_start_angle, end=fillet_end_angle),
    (0, OVERALL_LENGTH),
])
s3d.revolve("RevolvedSolid", profile)