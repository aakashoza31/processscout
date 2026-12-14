import sand3d as s3d

INNER_DIA = 14.6
OUTER_DIA = 30.0
LENGTH = 20.0
COUNTERBORE_DIA = 5.0
CHAMFER_DIST = 0.5
RIB_CUT_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
POCKET_WIDTH = 3.0
POCKET_LENGTH = 5.0
POCKET_DEPTH = 5.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = OUTER_DIA / 2 - 4.0
MOUNT_HOLE_COUNT = 4
SHOULDER_DIA = 20.0
SHOULDER_LENGTH = 5.0

part = s3d.cylinder("Part", OUTER_DIA, LENGTH)
s3d.hole(part, INNER_DIA, depth=LENGTH)
s3d.chamfer(part, CHAMFER_DIST, edges="top", angle=45)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET), depth=LENGTH)
keyway = s3d.at(s3d.box("Keyway", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), x=OUTER_DIA / 2 - POCKET_WIDTH / 2, z=LENGTH - POCKET_DEPTH)
s3d.cut(part, keyway)
rib = s3d.at(s3d.box("Rib relief", RIB_WIDTH, RIB_THICKNESS, RIB_CUT_HEIGHT), z=LENGTH - RIB_CUT_HEIGHT)
s3d.cut(part, s3d.at(rib, on=s3d.ring(4, OUTER_DIA / 2 - RIB_THICKNESS / 2)))
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_DIA, SHOULDER_LENGTH), z=LENGTH - SHOULDER_LENGTH)
s3d.cut(part, shoulder)