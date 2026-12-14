import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_HEIGHT = 5.0
FLANGE_THICKNESS = 8.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 3.0
FILLET_RADIUS = 1.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_COUNT = 6
BOLT_CIRCLE_RADIUS = 30.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
base_radius = outer_radius - FLANGE_THICKNESS
inner_groove_radius = outer_radius - GROOVE_WIDTH
bottom_groove_z = BASE_HEIGHT - FLANGE_THICKNESS
top_groove_z = BASE_HEIGHT - GROOVE_DEPTH
profile = s3d.poly([
    (base_radius + CHAMFER_DISTANCE, bottom_groove_z),
    (inner_groove_radius - CHAMFER_DISTANCE, bottom_groove_z),
    (inner_groove_radius, bottom_groove_z + CHAMFER_DISTANCE),
    (inner_groove_radius, top_groove_z),
    (outer_radius, top_groove_z),
    (outer_radius, BASE_HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, BASE_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (base_radius + FILLET_RADIUS, BASE_HEIGHT),
    s3d.arc(center=(base_radius + FILLET_RADIUS, BASE_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (base_radius, 0),
    (base_radius, bottom_groove_z + CHAMFER_DISTANCE),
])
flange = s3d.revolve("LidFlange", profile)