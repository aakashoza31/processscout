import sand3d as s3d

OUTER_DIAMETER = 40.0
INNER_DIAMETER = 6.0
BASE_THICKNESS = 8.0
SHOULDER_HEIGHT = 12.0
SHOULDER_RADIUS = 16.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_COUNT = 4

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
top_height = BASE_THICKNESS + SHOULDER_HEIGHT
rib_radius = OUTER_DIAMETER / 2 - RIB_WIDTH / 2

profile = s3d.poly([
    (inner_radius + CHAMFER_SIZE, 0),
    (outer_radius - CHAMFER_SIZE, 0),
    (outer_radius, CHAMFER_SIZE),
    (outer_radius, BASE_THICKNESS - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, BASE_THICKNESS),
    (SHOULDER_RADIUS + CHAMFER_SIZE, BASE_THICKNESS),
    (SHOULDER_RADIUS, BASE_THICKNESS + CHAMFER_SIZE),
    (SHOULDER_RADIUS, top_height - CHAMFER_SIZE),
    (SHOULDER_RADIUS - CHAMFER_SIZE, top_height),
    (inner_radius + FILLET_RADIUS, top_height),
    s3d.arc(center=(inner_radius + FILLET_RADIUS, top_height - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (inner_radius, top_height - FILLET_RADIUS - CHAMFER_SIZE),
    (inner_radius, CHAMFER_SIZE),
    (inner_radius + CHAMFER_SIZE, 0),
])
spacer = s3d.revolve("Spacer", profile)
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius), x=0, y=0, z=top_height - RIB_HEIGHT)
s3d.join(spacer, ribs)