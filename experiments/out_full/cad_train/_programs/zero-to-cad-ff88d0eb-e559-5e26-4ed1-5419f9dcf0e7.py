import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_OUTER_OFFSET = 2.0
RIB_INNER_OFFSET = 2.0
INNER_HOLE_DIAMETER = 20.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
hole_radius = INNER_HOLE_DIAMETER / 2
rib_outer_radius = outer_radius - RIB_OUTER_OFFSET
rib_base_radius = hole_radius + RIB_INNER_OFFSET
top_z = BASE_THICKNESS + RIB_HEIGHT
profile = [
    (hole_radius + CHAMFER_DISTANCE, 0),
    (outer_radius - CHAMFER_DISTANCE, 0),
    (outer_radius, CHAMFER_DISTANCE),
    (outer_radius, BASE_THICKNESS),
    (rib_outer_radius, BASE_THICKNESS),
    (rib_outer_radius, top_z - FILLET_RADIUS),
    s3d.arc(center=(rib_outer_radius - FILLET_RADIUS, top_z - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (rib_base_radius + FILLET_RADIUS, top_z),
    s3d.arc(center=(rib_base_radius + FILLET_RADIUS, top_z - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (rib_base_radius, BASE_THICKNESS),
    (hole_radius, BASE_THICKNESS),
    (hole_radius, CHAMFER_DISTANCE),
]
washer = s3d.revolve("PressedWasher", profile)