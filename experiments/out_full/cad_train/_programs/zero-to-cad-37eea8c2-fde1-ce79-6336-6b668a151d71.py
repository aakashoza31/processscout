import sand3d as s3d

OUTER_DIAMETER = 70
CAP_HEIGHT = 30
WALL_THICKNESS = 4
RIB_HEIGHT = 4
RIB_THICKNESS = 3
CHAMFER_DISTANCE = 1.5
VENT_SLOT_WIDTH = 5
VENT_SLOT_LENGTH = 20
VENT_SLOT_SPACING = 15
NUM_VENT_SLOTS = 3
INNER_CAVITY_CLEARANCE = 2

outer_radius = OUTER_DIAMETER / 2
inner_cavity_radius = outer_radius - WALL_THICKNESS - INNER_CAVITY_CLEARANCE
rib_bottom = CAP_HEIGHT - RIB_HEIGHT
cavity_floor_height = CAP_HEIGHT - (CAP_HEIGHT - 2)
vent_depth = RIB_HEIGHT / 2
vent_center_radius = outer_radius - RIB_THICKNESS / 2 - VENT_SLOT_LENGTH / 2

cap = s3d.revolve("Cap", [(0, 0), (outer_radius, 0), (outer_radius, rib_bottom), (outer_radius + RIB_THICKNESS, rib_bottom), (outer_radius + RIB_THICKNESS, CAP_HEIGHT), (inner_cavity_radius, CAP_HEIGHT), (inner_cavity_radius, cavity_floor_height), (0, cavity_floor_height)])
s3d.pocket(cap, s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, chamfer=CHAMFER_DISTANCE), depth=vent_depth, on=s3d.ring(NUM_VENT_SLOTS, vent_center_radius))