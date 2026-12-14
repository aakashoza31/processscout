import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_HEIGHT = 12.0
WALL_THICKNESS = 2.0
GAP_THICKNESS = 1.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 6.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_COUNT = 8

outer_radius = OUTER_DIAMETER / 2
inner_cavity_radius = outer_radius - WALL_THICKNESS
inner_wall_outer_radius = outer_radius - WALL_THICKNESS - GAP_THICKNESS
inner_wall_inner_radius = inner_wall_outer_radius - WALL_THICKNESS
rib_center_radius = outer_radius - WALL_THICKNESS - 0.5

outer_shell = s3d.revolve("outer_shell", [(inner_cavity_radius, 0), (outer_radius, 0), (outer_radius, BASE_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, BASE_HEIGHT), (inner_cavity_radius, BASE_HEIGHT)])
inner_wall = s3d.revolve("inner_wall", [(inner_wall_inner_radius, 0), (inner_wall_outer_radius, 0), (inner_wall_outer_radius, BASE_HEIGHT), (inner_wall_inner_radius, BASE_HEIGHT)])
s3d.join(outer_shell, inner_wall)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_center_radius), z=BASE_HEIGHT)
s3d.join(outer_shell, ribs)