import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICK = 6.0
FRAME_OUTER_X = 70.0
FRAME_OUTER_Y = 50.0
FRAME_HEIGHT = 8.0
FRAME_INNER_X = 60.0
FRAME_INNER_Y = 40.0
RIM_OUTER_X = 80.0
RIM_OUTER_Y = 60.0
RIM_HEIGHT = 4.0
HOLE_DIA = 3.0
CHAMFER_DIST = 0.05

part = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), BASE_THICK)
frame = s3d.at(s3d.extrude("Frame", s3d.rect(FRAME_OUTER_X, FRAME_OUTER_Y, chamfer=CHAMFER_DIST), FRAME_HEIGHT), z=BASE_THICK)
rim = s3d.at(s3d.extrude("Rim", s3d.rect(RIM_OUTER_X, RIM_OUTER_Y, chamfer=CHAMFER_DIST), RIM_HEIGHT), z=BASE_THICK + FRAME_HEIGHT)
s3d.join(part, frame, rim)
pocket = s3d.at(s3d.extrude("Pocket", s3d.rect(FRAME_INNER_X, FRAME_INNER_Y), FRAME_HEIGHT + RIM_HEIGHT + 1.0), z=BASE_THICK)
s3d.cut(part, pocket)
s3d.hole(part, HOLE_DIA, on=[(0, 0), (FRAME_OUTER_X / 2, 0), (-FRAME_OUTER_X / 2, 0), (0, FRAME_OUTER_Y / 2), (0, -FRAME_OUTER_Y / 2)])