import sand3d as s3d

BRACE_WIDTH = 30.0
BRACE_HEIGHT = 70.0
BRACE_THICKNESS = 10.0
FLANGE_LENGTH = 30.0
FLANGE_HEIGHT = 20.0
CHAMFER = 1.0
RIB_COUNT = 5
RIB_SPACING = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 2.0
SET_SCREW_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_SPACING = 30.0

wall = s3d.at(s3d.rect(BRACE_WIDTH, BRACE_HEIGHT), on=s3d.Frame((-15, -5, 35), normal=(0, -1, 0)))
flange = s3d.at(s3d.rect(BRACE_WIDTH, FLANGE_HEIGHT), on=s3d.Frame((15, 5, 35), normal=(0, -1, 0)))
body = s3d.loft("wall mount brace", wall, flange)
s3d.chamfer(body, CHAMFER, angle=20)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, MOUNT_SPACING, on=s3d.Frame((0, 0, 20), normal=(0, 1, 0))))
s3d.hole(body, SET_SCREW_DIAMETER, on=s3d.Frame((15, 0, 35), normal=(1, 0, 0)))
ribs = s3d.at(s3d.box("rib pocket", RIB_DEPTH + CHAMFER, RIB_DEPTH + CHAMFER, RIB_HEIGHT), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING, on=s3d.Frame((29, 0, 35), normal=(0, 1, 0))))
s3d.cut(body, ribs)
