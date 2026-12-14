import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_WALL_THICKNESS = 4.0
FRAME_HEIGHT = 12.0
CLEARANCE_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.5
BOTTOM_FILLET = 0.8

frame_outer_length = BASE_LENGTH - 2 * FRAME_WALL_THICKNESS
frame_outer_width = BASE_WIDTH - 2 * FRAME_WALL_THICKNESS
frame_inner_length = frame_outer_length - 2 * FRAME_WALL_THICKNESS
frame_inner_width = frame_outer_width - 2 * FRAME_WALL_THICKNESS

base = s3d.box("tray", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.at(s3d.box("frame", frame_outer_length, frame_outer_width, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
cavity = s3d.at(s3d.box("cavity", frame_inner_length, frame_inner_width, BASE_THICKNESS + FRAME_HEIGHT + 1.0), z=-1.0)
s3d.cut(base, cavity)
s3d.chamfer(base, CHAMFER_SIZE, edges="frame.side")
s3d.fillet(base, BOTTOM_FILLET, edges="bottom")