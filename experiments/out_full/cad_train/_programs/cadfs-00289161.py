import sand3d as s3d

SHAFT_DIAMETER = 19.0
SHAFT_TOP = 42.0
SHAFT_BOTTOM_DEPTH = 59.0
FLANGE_DIAMETER = 32.0
FLANGE_THICKNESS = 5.0
FILLET_RADIUS = 4.0

shaft_radius = SHAFT_DIAMETER / 2
flange_radius = FLANGE_DIAMETER / 2
half_thickness = FLANGE_THICKNESS / 2
inner_radius = shaft_radius + FILLET_RADIUS
bottom_center_z = -half_thickness - FILLET_RADIUS
top_center_z = half_thickness + FILLET_RADIUS

profile = s3d.poly([
    (0, -SHAFT_BOTTOM_DEPTH),
    (shaft_radius, -SHAFT_BOTTOM_DEPTH),
    (shaft_radius, bottom_center_z),
    s3d.arc(center=(inner_radius, bottom_center_z), r=FILLET_RADIUS, start=180, end=90),
    (flange_radius, -half_thickness),
    (flange_radius, half_thickness),
    s3d.arc(center=(inner_radius, top_center_z), r=FILLET_RADIUS, start=-90, end=-180),
    (shaft_radius, SHAFT_TOP),
    (0, SHAFT_TOP),
])
part = s3d.revolve("FilletedFlangedShaft", profile)