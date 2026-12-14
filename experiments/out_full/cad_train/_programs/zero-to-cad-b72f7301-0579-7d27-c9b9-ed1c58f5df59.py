import sand3d as s3d

BORE_DIAMETER = 50.0
OUTER_DIAMETER = 100.0
COLLAR_WIDTH = 80.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 2.0

bore_radius = BORE_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
inner_fillet_center_radius = bore_radius + FILLET_RADIUS
collar = s3d.revolve("collar", [
    (outer_radius - CHAMFER_SIZE, 0),
    (outer_radius, CHAMFER_SIZE),
    (outer_radius, COLLAR_WIDTH - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, COLLAR_WIDTH),
    (inner_fillet_center_radius, COLLAR_WIDTH),
    s3d.arc(center=(inner_fillet_center_radius, COLLAR_WIDTH - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (bore_radius, FILLET_RADIUS),
    s3d.arc(center=(inner_fillet_center_radius, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
    (outer_radius - CHAMFER_SIZE, 0),
])