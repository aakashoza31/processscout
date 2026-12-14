import sand3d as s3d

BODY_LENGTH = 80
BODY_WIDTH = 40
BODY_THICKNESS = 12
WALL_THICKNESS = 4
DOVETAIL_DEPTH = 6
DOVETAIL_WIDTH_TOP = 20
DOVETAIL_WIDTH_BOTTOM = 30
ENTRY_CHAMFER = 1.5
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 30
RIB_WIDTH = 6
RIB_HEIGHT = 2
RIB_SPACING = 12
NUM_RIBS = 3

body = s3d.box("ClampBody", 2 * BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS)
dovetail_profile = s3d.poly([(-DOVETAIL_WIDTH_BOTTOM / 2, BODY_THICKNESS / 2), (DOVETAIL_WIDTH_BOTTOM / 2, BODY_THICKNESS / 2), (DOVETAIL_WIDTH_TOP / 2, 0), (-DOVETAIL_WIDTH_TOP / 2, 0)])
dovetail_frame = s3d.Frame((BODY_LENGTH - DOVETAIL_DEPTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
dovetail_tool = s3d.extrude("DovetailCutter", dovetail_profile, DOVETAIL_DEPTH + ENTRY_CHAMFER, on=dovetail_frame)
s3d.cut(body, dovetail_tool)
hole_frames = [s3d.Frame((0, MOUNT_HOLE_SPACING / 2, BODY_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, BODY_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(body, MOUNT_HOLE_DIA, on=hole_frames)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(NUM_RIBS, 2, RIB_SPACING, BODY_WIDTH / 2).move(x=-BODY_LENGTH + RIB_SPACING * 2, z=BODY_THICKNESS))
s3d.join(body, ribs)