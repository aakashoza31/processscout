import sand3d as s3d
import math

CAP_HEIGHT = 40.0
BASE_RADIUS = 20.0
TOP_RADIUS = 12.0
WALL_THICKNESS = 1.0
LIP_HEIGHT = 4.0
LIP_CHAMFER = 0.5
INNER_CLEARANCE = 0.2

inner_diameter = 2 * (TOP_RADIUS - WALL_THICKNESS - INNER_CLEARANCE)
hole_radius = inner_diameter / 2
cone_length_factor = math.sqrt(CAP_HEIGHT**2 + TOP_RADIUS**2)
cone_offset = WALL_THICKNESS * cone_length_factor
inner_cone_radius_at_z0 = cone_offset / CAP_HEIGHT
inner_body_radius = BASE_RADIUS - WALL_THICKNESS
inner_lip_radius = BASE_RADIUS + LIP_HEIGHT - WALL_THICKNESS
inner_body_top_z = CAP_HEIGHT - LIP_HEIGHT - WALL_THICKNESS
inner_lip_bottom_z = CAP_HEIGHT - LIP_HEIGHT + WALL_THICKNESS
inner_top_z = CAP_HEIGHT - WALL_THICKNESS

cap = s3d.revolve("Cap", [
    (BASE_RADIUS, 0),
    (BASE_RADIUS, CAP_HEIGHT - LIP_HEIGHT),
    (BASE_RADIUS + LIP_HEIGHT, CAP_HEIGHT - LIP_HEIGHT),
    (BASE_RADIUS + LIP_HEIGHT, CAP_HEIGHT - LIP_CHAMFER),
    (BASE_RADIUS + LIP_HEIGHT - LIP_CHAMFER, CAP_HEIGHT),
    (hole_radius + LIP_CHAMFER, CAP_HEIGHT),
    (hole_radius, CAP_HEIGHT - LIP_CHAMFER),
    (hole_radius, inner_top_z),
    (inner_lip_radius, inner_top_z),
    (inner_lip_radius, inner_lip_bottom_z),
    (inner_body_radius, inner_lip_bottom_z),
    (inner_body_radius, inner_body_top_z),
    (inner_cone_radius_at_z0, 0),
])