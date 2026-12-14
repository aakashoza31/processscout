import sand3d as s3d

INLET_DIAMETER = 12.0
TOP_DIAMETER = 30.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 80.0
CAP_HEIGHT = 15.0
THREAD_PITCH = 2.0
THREAD_DEPTH = 1.0
THREAD_WIDTH = 1.2
CHAMFER_DISTANCE = 0.5

outer_tube_bottom_radius = INLET_DIAMETER / 2
outer_tube_top_radius = TOP_DIAMETER / 2
inner_tube_bottom_radius = (INLET_DIAMETER - 2 * WALL_THICKNESS) / 2
inner_tube_top_radius = (TOP_DIAMETER - 2 * WALL_THICKNESS) / 2
cap_outer_radius = (TOP_DIAMETER / 2) + WALL_THICKNESS
cap_inner_radius = (TOP_DIAMETER / 2) - WALL_THICKNESS
cap_top_z = TUBE_LENGTH + CAP_HEIGHT
chamfer_z = cap_top_z - CHAMFER_DISTANCE

s3d.revolve("Dipstick", [
    (outer_tube_bottom_radius, 0),
    (outer_tube_top_radius, TUBE_LENGTH),
    (cap_outer_radius, TUBE_LENGTH),
    (cap_outer_radius, chamfer_z),
    (cap_outer_radius - CHAMFER_DISTANCE, cap_top_z),
    (cap_inner_radius + CHAMFER_DISTANCE, cap_top_z),
    (cap_inner_radius, chamfer_z),
    (cap_inner_radius, TUBE_LENGTH),
    (inner_tube_bottom_radius, 0),
])