import sand3d as s3d

HOPPER_HEIGHT = 80.0
TOP_OUTER_DIA = 80.0
BOTTOM_OUTER_DIA = 40.0
WALL_THICKNESS = 3.0
LIP_HEIGHT = 5.0
RIB_COUNT = 6
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 8.0
THREAD_MINOR_DIA = 16.0
THREAD_CLEARANCE = 0.5
THREAD_LENGTH = 15.0
EXTRA_OVERLAP = 1.0
CHAMFER_SIZE = 0.5

bottom_outer_radius = BOTTOM_OUTER_DIA / 2
top_outer_radius = TOP_OUTER_DIA / 2
opening_radius = THREAD_MINOR_DIA / 2 + THREAD_CLEARANCE
neck_radius = THREAD_MINOR_DIA / 2
outer_top_z = HOPPER_HEIGHT - WALL_THICKNESS + LIP_HEIGHT
outer_slope_top_z = HOPPER_HEIGHT - WALL_THICKNESS
inner_slope_bottom_z = WALL_THICKNESS
inner_slope_top_z = outer_slope_top_z - WALL_THICKNESS
profile = [
    (neck_radius, -THREAD_LENGTH - EXTRA_OVERLAP),
    (neck_radius, WALL_THICKNESS + EXTRA_OVERLAP),
    (bottom_outer_radius, 0.0),
    (bottom_outer_radius + WALL_THICKNESS, WALL_THICKNESS),
    (top_outer_radius + WALL_THICKNESS, outer_slope_top_z),
    (top_outer_radius + WALL_THICKNESS, outer_top_z - CHAMFER_SIZE),
    (top_outer_radius + WALL_THICKNESS - CHAMFER_SIZE, outer_top_z),
    (top_outer_radius, outer_top_z),
    (top_outer_radius, inner_slope_top_z),
    (bottom_outer_radius, inner_slope_bottom_z),
    (opening_radius, 0.0),
    (opening_radius, -WALL_THICKNESS),
    (neck_radius, -THREAD_LENGTH - EXTRA_OVERLAP),
]
hopper = s3d.revolve("Hopper", profile)