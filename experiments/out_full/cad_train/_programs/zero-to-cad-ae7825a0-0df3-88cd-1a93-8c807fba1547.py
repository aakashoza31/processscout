import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 10.0
OUTER_FILLET_RADIUS = 5.0
EDGE_CHAMFER_LENGTH = 2.0
NOTCH_WIDTH = 6.0
NOTCH_HEIGHT = 12.0
NOTCH_COUNT = 4
RIB_COUNT = 8
RIB_WIDTH = 3.0
RIB_LENGTH = 8.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
notch_radius = outer_radius - NOTCH_WIDTH / 2
rib_radius = inner_radius + RIB_OFFSET
profile = s3d.poly([
    (inner_radius + EDGE_CHAMFER_LENGTH, 0),
    (inner_radius, EDGE_CHAMFER_LENGTH),
    (inner_radius, PLATE_THICKNESS - OUTER_FILLET_RADIUS),
    s3d.arc(center=(inner_radius + OUTER_FILLET_RADIUS, PLATE_THICKNESS - OUTER_FILLET_RADIUS), r=OUTER_FILLET_RADIUS, start=180, end=90),
    (outer_radius - OUTER_FILLET_RADIUS, PLATE_THICKNESS),
    s3d.arc(center=(outer_radius - OUTER_FILLET_RADIUS, PLATE_THICKNESS - OUTER_FILLET_RADIUS), r=OUTER_FILLET_RADIUS, start=90, end=0),
    (outer_radius, EDGE_CHAMFER_LENGTH),
    (outer_radius - EDGE_CHAMFER_LENGTH, 0),
])
plate = s3d.revolve("Plate", profile)
notches = s3d.at(s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, PLATE_THICKNESS + EDGE_CHAMFER_LENGTH), on=s3d.ring(NOTCH_COUNT, notch_radius), z=PLATE_THICKNESS / 2)
s3d.cut(plate, notches)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius), z=PLATE_THICKNESS - RIB_THICKNESS)
s3d.join(plate, ribs)