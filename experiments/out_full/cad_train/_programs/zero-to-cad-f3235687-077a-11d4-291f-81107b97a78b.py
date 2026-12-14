import sand3d as s3d

HUB_DIA = 30.0
HUB_LEN = 15.0
SHOULDER_TOP = 40.0
SHOULDER_LEN = 20.0
BODY_DIA = 70.0
BODY_LEN = 45.0
FILLET_RADIUS = 3.0

hub_radius = HUB_DIA / 2
shoulder_radius = SHOULDER_TOP / 2
body_radius = BODY_DIA / 2
shoulder_end_z = HUB_LEN + SHOULDER_LEN
body_top_z = shoulder_end_z + BODY_LEN
fillet_start_z = body_top_z - FILLET_RADIUS
fillet_top_radius = body_radius - FILLET_RADIUS
shoulder_arc_radius = (118.06) ** 0.5

profile = s3d.poly([
    (0, 0),
    (hub_radius, 0),
    (hub_radius, HUB_LEN),
    s3d.arc(center=(14.17, 25.83), r=shoulder_arc_radius, start=-85.6, end=52.13),
    (shoulder_radius, shoulder_end_z),
    (body_radius, shoulder_end_z),
    (body_radius, fillet_start_z),
    s3d.arc(center=(fillet_top_radius, fillet_start_z), r=FILLET_RADIUS, start=0, end=90),
    (0, body_top_z),
])
part = s3d.revolve("revolved_parametric_solid", profile)