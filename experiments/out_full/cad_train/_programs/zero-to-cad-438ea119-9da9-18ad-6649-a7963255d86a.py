import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 30.0
THICKNESS = 12.0
FILLET_RADIUS = 2.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_CLEARANCE = 4.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
hole_center_radius = outer_radius - SET_SCREW_CLEARANCE
profile = s3d.poly([
    s3d.arc(center=(inner_radius + FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    s3d.arc(center=(inner_radius + FILLET_RADIUS, THICKNESS - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
])
collar = s3d.revolve("collar", profile)
s3d.hole(collar, SET_SCREW_DIAMETER, on=s3d.ring(3, hole_center_radius, start=0, angle=120))