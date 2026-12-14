import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 3.0

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
rib_inner_radius = outer_radius - RIB_WIDTH
washer = s3d.revolve("Washer", [
    (inner_radius + CHAMFER_SIZE, 0),
    (outer_radius - CHAMFER_SIZE, 0),
    (outer_radius, CHAMFER_SIZE),
    (outer_radius, PLATE_THICKNESS + RIB_HEIGHT - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, PLATE_THICKNESS + RIB_HEIGHT),
    (rib_inner_radius + CHAMFER_SIZE, PLATE_THICKNESS + RIB_HEIGHT),
    (rib_inner_radius, PLATE_THICKNESS + RIB_HEIGHT - CHAMFER_SIZE),
    (rib_inner_radius, PLATE_THICKNESS),
    (inner_radius, PLATE_THICKNESS),
    (inner_radius, CHAMFER_SIZE),
])