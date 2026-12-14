import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICK = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_WALL_THICK = 4.0
RIB_THICK = 2.0
RIB_HEIGHT = FRAME_HEIGHT
HOLE_DIA = 4.0
HOLE_SPACING = 30.0
CHAMFER_DIM = 0.5
INNER_LEN = FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICK
INNER_WID = FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICK
base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICK)
outer = s3d.extrude("frame outer", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH, chamfer=CHAMFER_DIM), FRAME_HEIGHT)
inner = s3d.extrude("frame cavity", s3d.rect(INNER_LEN, INNER_WID, chamfer=CHAMFER_DIM), FRAME_HEIGHT + 0.01)
frame = s3d.cut(outer, inner)
frame = s3d.at(frame, z=BASE_THICK)
s3d.join(base, frame)
long_rib = s3d.at(s3d.box("long rib", INNER_LEN, RIB_THICK, RIB_HEIGHT), z=BASE_THICK)
cross_rib = s3d.at(s3d.box("cross rib", RIB_THICK, INNER_WID, RIB_HEIGHT), z=BASE_THICK)
s3d.join(base, long_rib, cross_rib)
hole_frames = [s3d.Frame((HOLE_SPACING, 0, 0)), s3d.Frame((-HOLE_SPACING / 2, HOLE_SPACING * 0.866, 0)), s3d.Frame((-HOLE_SPACING / 2, -HOLE_SPACING * 0.866, 0))]
s3d.hole(base, HOLE_DIA, on=hole_frames)