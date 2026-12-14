import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 20.0
FRAME_LEG_WIDTH = 12.0
CHAMFER_DIST = 1.0
HOLE_DIA = 4.0
base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST)
s3d.chamfer(base, CHAMFER_DIST, angle=30)
frame = s3d.box("frame", BASE_LENGTH, BASE_WIDTH, FRAME_HEIGHT)
s3d.chamfer(frame, CHAMFER_DIST)
s3d.join(frame, base)
cavity_height = FRAME_HEIGHT + CHAMFER_DIST + CHAMFER_DIST / 1000
cavity = s3d.at(s3d.box("cavity", BASE_LENGTH - FRAME_LEG_WIDTH, BASE_WIDTH - FRAME_LEG_WIDTH, cavity_height), z=-CHAMFER_DIST - CHAMFER_DIST / 1000)
s3d.cut(frame, cavity)
s3d.hole(frame, HOLE_DIA, on=[(-BASE_LENGTH / 2 + FRAME_LEG_WIDTH / 2, 0), (BASE_LENGTH / 2 - FRAME_LEG_WIDTH / 2, 0), (0, BASE_WIDTH / 2 - FRAME_LEG_WIDTH / 2), (0, -BASE_WIDTH / 2 + FRAME_LEG_WIDTH / 2), (0, 0)], depth=FRAME_HEIGHT + CHAMFER_DIST)