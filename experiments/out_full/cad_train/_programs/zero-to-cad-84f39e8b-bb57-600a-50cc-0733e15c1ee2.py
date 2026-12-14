import sand3d as s3d

OVERALL_DIAMETER = 50.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 20.0
OUTER_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 1.0
MOUNT_TAB_WIDTH = 6.0
MOUNT_TAB_THICKNESS = 3.0
MOUNT_TAB_HEIGHT = 12.0

inner_radius = OVERALL_DIAMETER / 2 - WALL_THICKNESS
rib_outer_radius = inner_radius + RIB_WIDTH
cap = s3d.revolve("cap", [
    (0, 0),
    (OVERALL_DIAMETER / 2 - EDGE_CHAMFER, 0),
    (OVERALL_DIAMETER / 2, EDGE_CHAMFER),
    (OVERALL_DIAMETER / 2, CAP_HEIGHT - RIB_HEIGHT / 2),
    (rib_outer_radius, CAP_HEIGHT - RIB_HEIGHT / 2),
    (rib_outer_radius, CAP_HEIGHT + RIB_HEIGHT / 2 - OUTER_FILLET_RADIUS),
    s3d.tangent_arc((rib_outer_radius - OUTER_FILLET_RADIUS, CAP_HEIGHT + RIB_HEIGHT / 2)),
    (inner_radius + OUTER_FILLET_RADIUS, CAP_HEIGHT + RIB_HEIGHT / 2),
    s3d.tangent_arc((inner_radius, CAP_HEIGHT + RIB_HEIGHT / 2 - OUTER_FILLET_RADIUS)),
    (inner_radius, WALL_THICKNESS),
    (0, WALL_THICKNESS),
])
tabs = s3d.at(s3d.box("mount tab", MOUNT_TAB_HEIGHT, MOUNT_TAB_WIDTH, MOUNT_TAB_THICKNESS), y=CAP_HEIGHT / 2, z=-MOUNT_TAB_THICKNESS / 2)
other_tab = s3d.at(s3d.copy(tabs), y=-CAP_HEIGHT / 2)
s3d.join(cap, tabs, other_tab)