import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_DIAMETER = 20.0
BODY_LENGTH = 60.0
SHOULDER_RADIUS = 20.0
SHOULDER_WIDTH = 15.0
TOTAL_LENGTH = BODY_LENGTH + SHOULDER_WIDTH
CHAMFER_SIZE = 1.0
SET_SCREW_DIA = 4.0
SET_SCREW_DEPTH = 5.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 3.0
KEYWAY_LENGTH = BODY_LENGTH - 10.0
KEYWAY_START = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 2.0
RIB_SPACING = 12.0
POCKET_DEPTH = 4.0
POCKET_HEIGHT = 12.0
POCKET_WIDTH = 15.0
CUTTER_EXTRA = CHAMFER_SIZE * 2

body = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_LENGTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_WIDTH), z=BODY_LENGTH)
s3d.join(body, shoulder)
s3d.hole(body, INNER_DIAMETER, depth=TOTAL_LENGTH + CUTTER_EXTRA)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")
keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, KEYWAY_LENGTH), x=INNER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=KEYWAY_START)
s3d.cut(body, keyway)
rib_frames = [s3d.Frame((0, 0, 7.0)), s3d.Frame((0, 0, 19.0)), s3d.Frame((0, 0, 31.0)), s3d.Frame((0, 0, 43.0)), s3d.Frame((0, 0, 55.0)), s3d.Frame((0, 0, 67.0))]
ribs = s3d.at(s3d.box("Rib cut", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH), x=OUTER_RADIUS - RIB_DEPTH / 2, on=rib_frames)
pocket = s3d.at(s3d.box("Pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=SHOULDER_RADIUS - POCKET_DEPTH / 2, z=BODY_LENGTH - POCKET_HEIGHT)
s3d.cut(body, pocket, ribs)
