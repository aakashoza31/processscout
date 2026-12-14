import sand3d as s3d

BASE_DIAMETER = 80.0
TOP_DIAMETER = 60.0
CAP_HEIGHT = 30.0
MID_HEIGHT_FRAC1 = 0.4
MID_HEIGHT_FRAC2 = 0.7
MID_RADIUS_FACTOR1 = 0.9
MID_RADIUS_FACTOR2 = 0.85
RAISED_EDGE_HEIGHT = 5.0
RAISED_EDGE_EXTRA_RADIUS = 4.0
FILLET_RADIUS = 2.0
THREAD_DIAMETER = 20.0
THREAD_LENGTH = 12.0

base_radius = BASE_DIAMETER / 2
top_radius = TOP_DIAMETER / 2
mid_z1 = CAP_HEIGHT * MID_HEIGHT_FRAC1
mid_z2 = CAP_HEIGHT * MID_HEIGHT_FRAC2
mid_radius1 = base_radius * MID_RADIUS_FACTOR1
mid_radius2 = base_radius * MID_RADIUS_FACTOR2
rim_outer_radius = top_radius + RAISED_EDGE_EXTRA_RADIUS
rim_base_radius = rim_outer_radius - FILLET_RADIUS
straight_side_top = CAP_HEIGHT + RAISED_EDGE_HEIGHT - FILLET_RADIUS

# Quarter-round rim fillets sampled at 45 degrees; profile coordinates are radius, height.
rim_rounding_profile = [
    (32.59, 30.59), (33.41, 31.41), (rim_outer_radius, 32),
    (rim_outer_radius, straight_side_top), (33.41, 34.41), (32.59, 34.59)
]
cap = s3d.revolve("LoftedCap", s3d.poly([
    (0, 0), (base_radius, 0), (mid_radius1, mid_z1), (mid_radius2, mid_z2),
    (top_radius, CAP_HEIGHT), (rim_base_radius, CAP_HEIGHT),
    *rim_rounding_profile,
    (rim_base_radius, CAP_HEIGHT + RAISED_EDGE_HEIGHT), (0, CAP_HEIGHT + RAISED_EDGE_HEIGHT)
]))