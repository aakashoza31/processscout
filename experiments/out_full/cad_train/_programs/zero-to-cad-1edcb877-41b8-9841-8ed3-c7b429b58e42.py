import sand3d as s3d

OUTER_DIAMETER = 100.0
INNER_DIAMETER = 40.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
INNER_FILLET_RADIUS = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
arc_center_radius = inner_radius - INNER_FILLET_RADIUS
arc_center_height = INNER_FILLET_RADIUS
profile = s3d.poly([
    (inner_radius, INNER_FILLET_RADIUS),
    s3d.arc(center=(arc_center_radius, arc_center_height), r=INNER_FILLET_RADIUS, start=0, end=-90),
    (inner_radius - INNER_FILLET_RADIUS, 0),
    (outer_radius - RIB_WIDTH, 0),
    (outer_radius - RIB_WIDTH, PLATE_THICKNESS),
    (outer_radius - RIB_WIDTH, PLATE_THICKNESS + RIB_HEIGHT),
    (outer_radius, PLATE_THICKNESS + RIB_HEIGHT),
    (outer_radius, 0),
    (inner_radius, PLATE_THICKNESS),
])
result = s3d.revolve("RevolvedProfile", profile)