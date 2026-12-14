import sand3d as s3d
OUTER_RADIUS = 20.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CHAMFER_DIST = 0.5
GASKET_GROOVE_DEPTH = 2.0
GASKET_GROOVE_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 1.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = OUTER_RADIUS - WALL_THICKNESS - 2.0
TAB_HEIGHT = 3.0
TAB_WIDTH = 2.0
TAB_THICKNESS = 1.5
TAB_COUNT = 8
INNER_REINF_RADIUS = 2.0
INNER_REINF_HEIGHT = 4.0
LEDGE_HEIGHT = 1.5
LEDGE_RADIUS = OUTER_RADIUS - 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CUTTER_EXTRA = WALL_THICKNESS
CUTTER_DEPTH = CAP_HEIGHT + 2 * CUTTER_EXTRA
body = s3d.cylinder("Cap", 2 * OUTER_RADIUS, CAP_HEIGHT)
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=30)
cavity_depth = CAP_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Interior cavity", 2 * INNER_RADIUS, cavity_depth), z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove_depth = GASKET_GROOVE_DEPTH + CUTTER_EXTRA
groove = s3d.at(s3d.cylinder("Gasket groove cutter", 2 * GASKET_GROOVE_RADIUS, groove_depth), z=CAP_HEIGHT - groove_depth)
s3d.cut(body, groove)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=CUTTER_DEPTH, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
tabs = s3d.at(s3d.box("Top tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), on=s3d.ring(TAB_COUNT, OUTER_RADIUS - TAB_THICKNESS), z=CAP_HEIGHT)
s3d.join(body, tabs)
ledge = s3d.cylinder("Stacking ledge", 2 * LEDGE_RADIUS, LEDGE_HEIGHT)
s3d.join(body, ledge)
reinforcement = s3d.at(s3d.cylinder("Internal reinforcement", 2 * INNER_REINF_RADIUS, INNER_REINF_HEIGHT), z=LEDGE_HEIGHT)
s3d.join(body, reinforcement)