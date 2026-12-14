import sand3d as s3d

BASE_DIAMETER = 70.0
MID_DIAMETER = 80.0
TOP_DIAMETER = 60.0
BODY_HEIGHT = 80.0
MID_HEIGHT = 40.0
LIP_HEIGHT = 10.0
LIP_THICKNESS = 5.0
FILLET_RADIUS = 2.0

base_radius = BASE_DIAMETER / 2
mid_radius = MID_DIAMETER / 2
top_radius = TOP_DIAMETER / 2
inner_radius = top_radius - LIP_THICKNESS
straight_lip_height = LIP_HEIGHT - FILLET_RADIUS
outer_fillet_center = top_radius - FILLET_RADIUS
inner_fillet_center = inner_radius + FILLET_RADIUS

vessel = s3d.revolve("ParametricBody", [
    (0, 0),
    (base_radius, 0),
    (mid_radius, MID_HEIGHT),
    (top_radius, BODY_HEIGHT),
    (top_radius, BODY_HEIGHT + straight_lip_height),
    s3d.arc(center=(outer_fillet_center, BODY_HEIGHT + straight_lip_height), r=FILLET_RADIUS, start=0, end=90),
    (inner_radius, BODY_HEIGHT + LIP_HEIGHT),
    (inner_radius, BODY_HEIGHT),
    (0, BODY_HEIGHT),
])