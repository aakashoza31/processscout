import sand3d as s3d
import math

BORE_DIAMETER = 80.0
OUTER_DIAMETER = 100.0
COLLAR_HEIGHT = 30.0
HUB_HEIGHT = 5.0
HUB_RATIO = 0.5
KNURL_PITCH = 4.0
KNURL_HEIGHT = 2.0
KNURL_WIDTH = KNURL_PITCH * 0.6
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 12.0

collar = s3d.revolve("Collar", [(BORE_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, COLLAR_HEIGHT), (BORE_DIAMETER / 2, COLLAR_HEIGHT), (BORE_DIAMETER / 2, HUB_HEIGHT), (BORE_DIAMETER / 2 * HUB_RATIO, HUB_HEIGHT), (BORE_DIAMETER / 2 * HUB_RATIO, 0)])
s3d.chamfer(collar, CHAMFER_SIZE)
knurl_count = max(6, int(2 * math.pi * (OUTER_DIAMETER / 2) / KNURL_PITCH))
cutter = s3d.box("knurl cutter", KNURL_WIDTH, KNURL_HEIGHT, COLLAR_HEIGHT)
cutter = s3d.at(cutter, x=OUTER_DIAMETER / 2, y=0)
s3d.cut(collar, s3d.at(cutter, on=s3d.ring(knurl_count, 0)))
holes = s3d.cylinder("mount cutter", MOUNT_HOLE_DIAMETER, COLLAR_HEIGHT + 2)
holes = s3d.at(holes, x=OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET, z=COLLAR_HEIGHT / 2)
s3d.cut(collar, holes, s3d.transform(s3d.copy(holes), mirror="x"))