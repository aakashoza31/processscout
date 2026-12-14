import sand3d as s3d

CAP_OUTER_DIA = 60
CAP_LENGTH = 30
FLANGE_THICKNESS = 10
FLANGE_HEIGHT = 15
WALL_THICKNESS = 3
SNAP_FINGER_WIDTH = 5
SNAP_FINGER_DEPTH = 8
SNAP_FINGER_COUNT = 12
CHAMFER_DIST = 6
CHAMFER_CUT_COUNT = 12

outer_radius = CAP_OUTER_DIA / 2
flange_outer_radius = outer_radius + FLANGE_THICKNESS
body = s3d.cylinder("cap", CAP_OUTER_DIA, CAP_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * flange_outer_radius, FLANGE_HEIGHT), z=CAP_LENGTH)
s3d.join(body, flange)
cavity_cap = s3d.at(s3d.cylinder("cap cavity", CAP_OUTER_DIA - 2 * WALL_THICKNESS, CAP_LENGTH - WALL_THICKNESS), z=WALL_THICKNESS)
cavity_flange = s3d.at(s3d.cylinder("flange cavity", 2 * (flange_outer_radius - WALL_THICKNESS), FLANGE_HEIGHT - WALL_THICKNESS), z=CAP_LENGTH)
s3d.cut(body, cavity_cap, cavity_flange)
slot_frames = s3d.ring(SNAP_FINGER_COUNT, flange_outer_radius - SNAP_FINGER_DEPTH / 2)
slot_tool = s3d.at(s3d.box("snap slot", SNAP_FINGER_DEPTH, SNAP_FINGER_WIDTH, FLANGE_HEIGHT), z=CAP_LENGTH + FLANGE_HEIGHT / 2, on=slot_frames)
s3d.cut(body, slot_tool)