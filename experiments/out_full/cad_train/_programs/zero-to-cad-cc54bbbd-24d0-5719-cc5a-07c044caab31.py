import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
CHAMFER_DISTANCE = 1.0
FRAME_OUTER = 60.0
FRAME_INNER = 40.0
FRAME_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
GRID_SPACING = 20.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT), z=BASE_THICKNESS)
opening = s3d.at(s3d.extrude("opening", s3d.rect(FRAME_INNER, FRAME_INNER), FRAME_HEIGHT), z=BASE_THICKNESS)
frame = s3d.cut(frame, opening)
base = s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 3, GRID_SPACING, GRID_SPACING))