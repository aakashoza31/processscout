import sand3d as s3d
import math

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 10.0
HUB_OUTER_DIA = 40.0
HUB_HEIGHT = 15.0
HUB_INNER_DIA = 20.0
THREAD_OUTER_DIA = 12.0
THREAD_INNER_DIA = 6.0
THREAD_OUTER_DEPTH = 8.0
THREAD_INNER_DEPTH = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 6.0
HEX_DEPTH = 4.0
CHAMFER_LEN = 1.0

base = s3d.cylinder("flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_OUTER_DIA, HUB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, hub)
s3d.hole(base, HUB_INNER_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
notch = s3d.at(s3d.box("notch cutter", NOTCH_WIDTH, FLANGE_THICKNESS * 1.5, FLANGE_THICKNESS * 2.0), x=FLANGE_OUTER_DIA / 2.0 - NOTCH_DEPTH, z=0)
s3d.cut(base, notch)
s3d.chamfer(base, CHAMFER_LEN, angle=math.degrees(math.radians(1.0)) )