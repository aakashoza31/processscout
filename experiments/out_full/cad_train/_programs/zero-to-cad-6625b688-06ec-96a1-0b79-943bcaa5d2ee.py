import sand3d as s3d
FRAME_LENGTH = 80.0
RIB_WIDTH_START = 40.0
RIB_WIDTH_END = 48.0
RIB_HEIGHT_START = 5.0
RIB_HEIGHT_END = 7.5
NUM_STEPS = 6
STEP = FRAME_LENGTH / (NUM_STEPS - 1)
INSERT_RADIUS = 1.5
INSERT_DEPTH = 4.0
HOLE_RADIUS = 0.8
EDGE_CHAMFER = 0.5

frame = s3d.loft("Frame",
    s3d.at(s3d.rect(RIB_WIDTH_START, RIB_HEIGHT_START), z=0),
    s3d.at(s3d.rect(41.6, 5.5), z=STEP),
    s3d.at(s3d.rect(43.2, 6.0), z=2 * STEP),
    s3d.at(s3d.rect(44.8, 6.5), z=3 * STEP),
    s3d.at(s3d.rect(46.4, 7.0), z=4 * STEP),
    s3d.at(s3d.rect(RIB_WIDTH_END, RIB_HEIGHT_END), z=FRAME_LENGTH))
s3d.chamfer(frame, EDGE_CHAMFER, angle=1.0)