import sand3d as s3d

OUTER_RADIUS = 40
COVER_HEIGHT = 5
RIB_HEIGHT = 5
RIB_WIDTH = 5
WALL_THICKNESS = 2
CHAMFER_SIZE = 3
VENT_SLOT_WIDTH = 3
VENT_SLOT_LENGTH = 20
VENT_SLOT_SPACING = 12
VENT_ROWS = 2
VENT_COLUMNS = 5
MOUNT_HOLE_DIAM = 4
MOUNT_HOLE_OFFSET = 10

outer_body_radius = OUTER_RADIUS + RIB_WIDTH
inner_cavity_radius = OUTER_RADIUS - WALL_THICKNESS
body_height = COVER_HEIGHT + RIB_HEIGHT
profile = [(outer_body_radius - CHAMFER_SIZE, 0), (outer_body_radius, CHAMFER_SIZE), (outer_body_radius, body_height - CHAMFER_SIZE), (outer_body_radius - CHAMFER_SIZE, body_height), (inner_cavity_radius + CHAMFER_SIZE, body_height), (inner_cavity_radius, body_height - CHAMFER_SIZE), (inner_cavity_radius, CHAMFER_SIZE), (inner_cavity_radius + CHAMFER_SIZE, 0)]
cover = s3d.revolve("ParametricCover", profile)