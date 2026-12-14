import sand3d as s3d
import math

BODY_LENGTH = 80.0
BODY_WIDTH = 30.0
BODY_THICKNESS = 10.0
CORNER_RADIUS = 3.0
CHAMFER_DIST = 1.0
HEX_FLAT = 20.0
HEX_DIA = HEX_FLAT * 2 / math.sqrt(3)
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0
RIB_LENGTH = BODY_LENGTH - 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0

base = s3d.extrude("body", s3d.rect(BODY_LENGTH, BODY_WIDTH, r=CORNER_RADIUS), BODY_THICKNESS)
hex_tool = s3d.at(s3d.extrude("hex cutter", s3d.polygon(6, HEX_DIA), BODY_THICKNESS + RIB_HEIGHT + BODY_THICKNESS), z=-1)
s3d.cut(base, hex_tool)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BODY_LENGTH - 2 * MOUNT_HOLE_OFFSET, BODY_WIDTH - 2 * MOUNT_HOLE_OFFSET))
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, r=CORNER_RADIUS), RIB_HEIGHT), z=BODY_THICKNESS)
s3d.join(base, rib)