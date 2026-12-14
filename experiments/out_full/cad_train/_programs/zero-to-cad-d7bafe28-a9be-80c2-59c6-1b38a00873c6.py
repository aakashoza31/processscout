import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
FRAME_OUTER_DIA = 70.0
FRAME_INNER_DIA = 60.0
FRAME_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 10.0
HOLE_DIA = 4.0
HOLE_OFFSET = 30.0
CHAMFER_DIST = 0.5

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), BASE_THICKNESS)
cavity = s3d.at(s3d.extrude("Base cavity", s3d.rect(BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_DIST), BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
frame = s3d.extrude("Frame", s3d.circle(FRAME_OUTER_DIA), FRAME_HEIGHT)
s3d.hole(frame, FRAME_INNER_DIA)
s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DIST), RIB_HEIGHT), x=(FRAME_INNER_DIA / 2 + FRAME_OUTER_DIA / 2) / 2, z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))