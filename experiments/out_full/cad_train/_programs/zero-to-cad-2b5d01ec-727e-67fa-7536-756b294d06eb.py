import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 80
BASE_HEIGHT = 6
FRAME_OUTER_WIDTH = 60
FRAME_OUTER_DEPTH = 60
FRAME_HEIGHT = 10
OPENING_WIDTH = 45
OPENING_DEPTH = 45

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
frame_outer = s3d.at(s3d.box("Frame", FRAME_OUTER_WIDTH, FRAME_OUTER_DEPTH, FRAME_HEIGHT), z=BASE_HEIGHT)
frame_opening = s3d.at(s3d.box("Opening", OPENING_WIDTH, OPENING_DEPTH, FRAME_HEIGHT), z=BASE_HEIGHT)
s3d.cut(frame_outer, frame_opening)
s3d.join(base, frame_outer)