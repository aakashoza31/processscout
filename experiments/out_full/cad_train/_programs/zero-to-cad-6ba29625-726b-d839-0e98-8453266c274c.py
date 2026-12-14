import sand3d as s3d

FRAME_LENGTH = 80
FRAME_WIDTH = 50
FRAME_THICKNESS = 8
POCKET_LENGTH = 60
POCKET_WIDTH = 30
HOLE_DIAMETER = 4
HOLE_PATTERN_RADIUS = 20
RIB_THICKNESS = 4
RIB_HEIGHT = FRAME_THICKNESS
RIB_LENGTH = FRAME_WIDTH - 2 * 5
CHAMFER_DISTANCE = 1
NOTCH_OFFSET = 10
NOTCH_SIZE = 8

base = s3d.extrude("Frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=FRAME_THICKNESS)
notch = s3d.extrude("Notch cutter", s3d.polygon(3, NOTCH_SIZE), FRAME_THICKNESS + 16)
s3d.cut(base, s3d.at(notch, x=FRAME_LENGTH / 2 - NOTCH_OFFSET, y=FRAME_WIDTH / 2 - NOTCH_OFFSET, z=-8, rz=90))
rib = s3d.box("Rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=FRAME_LENGTH / 2 + RIB_THICKNESS / 2, z=FRAME_THICKNESS / 2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(base, rib, rib_other)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")