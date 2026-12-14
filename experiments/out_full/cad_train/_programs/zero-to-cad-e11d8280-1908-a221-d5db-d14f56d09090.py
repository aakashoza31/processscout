import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_WALL_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_COUNT = 3
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_MARGIN = 5.0
CHAMFER_SIZE = 0.5

INNER_LENGTH = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS
INNER_WIDTH = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame_outer = s3d.extrude("Frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT)
frame_opening = s3d.extrude("Frame opening", s3d.rect(INNER_LENGTH, INNER_WIDTH), FRAME_HEIGHT)
frame = s3d.cut(frame_outer, frame_opening)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)

rib = s3d.extrude("Rib", s3d.rect(INNER_LENGTH, RIB_THICKNESS), RIB_HEIGHT)
rib_frames = s3d.grid(1, RIB_COUNT, 0, INNER_WIDTH / (RIB_COUNT + 1))
ribs = s3d.at(rib, on=rib_frames, z=BASE_THICKNESS)
s3d.join(base, ribs)

hole_frames = s3d.grid(2, 2, INNER_LENGTH - 2 * HOLE_MARGIN, INNER_WIDTH - 2 * HOLE_MARGIN, stagger=False)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, depth=BASE_THICKNESS)
