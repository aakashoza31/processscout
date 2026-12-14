import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0
CHAMFER_DISTANCE = 0.5

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rim = s3d.extrude("peripheral rib", s3d.rect(BASE_LENGTH + 2 * RIB_WIDTH, BASE_WIDTH + 2 * RIB_WIDTH), RIB_HEIGHT)
s3d.cut(rim, s3d.extrude("rib opening", s3d.rect(BASE_LENGTH, BASE_WIDTH), RIB_HEIGHT))
s3d.join(base, rim)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT)
s3d.cut(frame, s3d.extrude("frame opening", s3d.rect(FRAME_OUTER_LENGTH - 2 * FRAME_THICKNESS, FRAME_OUTER_WIDTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT))
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
holes = s3d.grid(2, 2, FRAME_OUTER_LENGTH - 2 * HOLE_OFFSET, FRAME_OUTER_WIDTH - 2 * HOLE_OFFSET)
holes = holes + s3d.grid(1, 2, 0, FRAME_OUTER_WIDTH - 2 * HOLE_OFFSET)
holes = holes + s3d.grid(2, 1, FRAME_OUTER_LENGTH - 2 * HOLE_OFFSET, 0)
s3d.hole(base, HOLE_DIAMETER, on=holes)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")