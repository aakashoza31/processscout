import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_OUTER_DIM = 78.0
FRAME_INNER_DIM = 58.0
FRAME_HEIGHT = 4.0
CHAMFER_SIZE = 0.8

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.at(s3d.extrude("Frame", s3d.rect(FRAME_OUTER_DIM, FRAME_OUTER_DIM), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
s3d.cut(base, s3d.at(s3d.box("Cavity", FRAME_INNER_DIM, FRAME_INNER_DIM, FRAME_HEIGHT), z=BASE_THICKNESS))
s3d.chamfer(base, CHAMFER_SIZE, edges="side")