import sand3d as s3d

WAFER_LEN = 90.0
WAFER_WID = 70.0
WAFER_THICK = 5.0
CHANNEL_LEN = 60.0
CHANNEL_WIDTH = 10.0
CHANNEL_DEPTH = 2.0
CHUTE_LEN = 15.0
CHUTE_WIDTH = 4.0
CHUTE_DEPTH = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
HOLE_DIA = 4.0
HOLE_OFFSET = 10.0
CHAMFER_DIST = 0.5

wafer = s3d.extrude("wafer", s3d.poly([
    (-WAFER_LEN / 2 + CHAMFER_DIST, -WAFER_WID / 2),
    ( WAFER_LEN / 2 - CHAMFER_DIST, -WAFER_WID / 2),
    ( WAFER_LEN / 2, -WAFER_WID / 2 + CHAMFER_DIST),
    ( WAFER_LEN / 2,  WAFER_WID / 2 - CHAMFER_DIST),
    ( WAFER_LEN / 2 - CHAMFER_DIST,  WAFER_WID / 2),
    (-WAFER_LEN / 2 + CHAMFER_DIST,  WAFER_WID / 2),
    (-WAFER_LEN / 2,  WAFER_WID / 2 - CHAMFER_DIST),
    (-WAFER_LEN / 2, -WAFER_WID / 2 + CHAMFER_DIST),
]), WAFER_THICK)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT),
              on=[s3d.Frame((x, 0, -RIB_HEIGHT)) for x in (-22.5, -7.5, 7.5, 22.5)])
s3d.join(wafer, ribs)
channel_x = -WAFER_LEN / 2 + HOLE_OFFSET + CHANNEL_LEN / 2
chute_x = -WAFER_LEN / 2 + HOLE_OFFSET + CHUTE_LEN / 2
s3d.pocket(wafer, s3d.rect(CHUTE_LEN, CHUTE_WIDTH), depth=CHUTE_DEPTH,
           on=s3d.Frame((chute_x, 0, WAFER_THICK)))
s3d.pocket(wafer, s3d.rect(CHANNEL_LEN, CHANNEL_WIDTH), depth=CHANNEL_DEPTH,
           on=s3d.Frame((channel_x, 0, WAFER_THICK)))
s3d.hole(wafer, HOLE_DIA, depth=WAFER_THICK + RIB_HEIGHT, on=[
    s3d.Frame((-WAFER_LEN / 2 + HOLE_OFFSET, -WAFER_WID / 2 + HOLE_OFFSET, WAFER_THICK)),
    s3d.Frame(( WAFER_LEN / 2 - HOLE_OFFSET, -WAFER_WID / 2 + HOLE_OFFSET, WAFER_THICK)),
    s3d.Frame((-WAFER_LEN / 2 + HOLE_OFFSET,  WAFER_WID / 2 - HOLE_OFFSET, WAFER_THICK)),
    s3d.Frame(( WAFER_LEN / 2 - HOLE_OFFSET,  WAFER_WID / 2 - HOLE_OFFSET, WAFER_THICK)),
])