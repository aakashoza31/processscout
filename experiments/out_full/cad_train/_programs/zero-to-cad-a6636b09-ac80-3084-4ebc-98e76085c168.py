import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_THICKNESS = 5
FRAME_SIDES = 8
FRAME_DIAMETER = 70
FRAME_HEIGHT = 10

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.polygon(FRAME_SIDES, FRAME_DIAMETER), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)