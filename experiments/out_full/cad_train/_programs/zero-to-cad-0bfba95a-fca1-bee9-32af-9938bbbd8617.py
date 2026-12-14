import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
GASKET_GROOVE_DEPTH = 2.0
GASKET_GROOVE_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_RADIUS = 2.0
RIB_COUNT = 12
RIB_OFFSET = 1.5
OUTER_CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 40.0

cap_outer_radius = CAP_OUTER_DIAMETER / 2
cap_inner_radius = cap_outer_radius - WALL_THICKNESS
cap = s3d.revolve("Cap", [(cap_inner_radius, 0), (cap_outer_radius, 0), (cap_outer_radius, CAP_HEIGHT - OUTER_CHAMFER), (cap_outer_radius - OUTER_CHAMFER, CAP_HEIGHT), (cap_inner_radius + OUTER_CHAMFER, CAP_HEIGHT), (cap_inner_radius, CAP_HEIGHT - OUTER_CHAMFER)])
ribs = s3d.at(s3d.cylinder("Rib", 2 * RIB_RADIUS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, cap_outer_radius + RIB_OFFSET).move(y=-RIB_HEIGHT / 2), z=(CAP_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(cap, ribs)