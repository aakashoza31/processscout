import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
FRAME_OUTER_WIDTH = 70.0
FRAME_OUTER_DEPTH = 50.0
FRAME_HEIGHT = 12.0
FRAME_WALL_THICKNESS = 3.0
CHAMFER_SIZE = 0.5
FILLET_BASE = 1.0

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.fillet(base, FILLET_BASE, edges="side")
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
rib_x = s3d.at(s3d.box("Longitudinal rib", RIB_WIDTH, BASE_DEPTH, RIB_HEIGHT), z=BASE_THICKNESS)
rib_y = s3d.at(s3d.box("Cross rib", BASE_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
frame = s3d.at(s3d.box("Frame", FRAME_OUTER_WIDTH, FRAME_OUTER_DEPTH, FRAME_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
cavity = s3d.at(s3d.box("Frame cavity", FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS, FRAME_OUTER_DEPTH - 2 * FRAME_WALL_THICKNESS, FRAME_HEIGHT + 2 * BASE_THICKNESS), z=BASE_THICKNESS + RIB_HEIGHT - BASE_THICKNESS)
s3d.cut(frame, cavity)
s3d.chamfer(frame, CHAMFER_SIZE, edges="side", angle=30)
s3d.join(base, rib_x, rib_y, frame)