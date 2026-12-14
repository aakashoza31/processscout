import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
BLADE_ROOT_RADIUS = HUB_RADIUS + 0.5
BLADE_TIP_RADIUS = 45.0
BLADE_WIDTH = 12.0
LEADING_EDGE_RADIUS = 3.0
BLADE_THICKNESS = HUB_HEIGHT
FIN_COUNT = 5
FIN_THICKNESS = 1.0
FIN_HEIGHT = 4.0
FIN_EXTRUDE = 3.0
CHAMFER_SIZE = 0.8
BLADE_OVERLAP = -2.0

hub = s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT)
root_x = BLADE_ROOT_RADIUS + BLADE_OVERLAP
tip_x = BLADE_TIP_RADIUS + BLADE_OVERLAP
arc_center_x = root_x - LEADING_EDGE_RADIUS
half_width = BLADE_WIDTH / 2
blade_profile = s3d.poly([s3d.arc(center=(arc_center_x, 0), r=LEADING_EDGE_RADIUS, start=90, end=270), (tip_x - CHAMFER_SIZE, -half_width), (tip_x, -half_width + CHAMFER_SIZE), (tip_x, half_width - CHAMFER_SIZE), (tip_x - CHAMFER_SIZE, half_width)])
blade = s3d.extrude("blade", blade_profile, BLADE_THICKNESS)
s3d.join(hub, blade)
span_start = BLADE_ROOT_RADIUS + (BLADE_TIP_RADIUS - BLADE_ROOT_RADIUS) * 0.2
span_end = BLADE_ROOT_RADIUS + (BLADE_TIP_RADIUS - BLADE_ROOT_RADIUS) * 0.8
fins = s3d.at(s3d.box("fin", FIN_THICKNESS, FIN_HEIGHT, FIN_EXTRUDE), on=s3d.grid(FIN_COUNT, 1, (span_end - span_start) / (FIN_COUNT - 1)).move(x=(span_start + span_end) / 2), z=HUB_HEIGHT)
s3d.join(hub, fins)