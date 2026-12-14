import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
FLANGE_LENGTH = 40.0
FLANGE_HEIGHT = 15.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 5.0
CAVITY_RADIUS = 8.0
CAVITY_DEPTH = 12.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 12.0
CHAMFER_SIZE = 1.0

profile = [(-BLOCK_LENGTH / 2 - FLANGE_LENGTH / 2, -BLOCK_WIDTH / 2),
           (BLOCK_LENGTH / 2 - FLANGE_LENGTH / 2, -BLOCK_WIDTH / 2),
           (BLOCK_LENGTH / 2 - FLANGE_LENGTH / 2, BLOCK_WIDTH / 2 - FLANGE_HEIGHT),
           (BLOCK_LENGTH / 2 + FLANGE_LENGTH / 2, BLOCK_WIDTH / 2 - FLANGE_HEIGHT),
           (BLOCK_LENGTH / 2 + FLANGE_LENGTH / 2, BLOCK_WIDTH / 2),
           (BLOCK_LENGTH / 2 - FLANGE_LENGTH / 2, BLOCK_WIDTH / 2),
           (-BLOCK_LENGTH / 2 - FLANGE_LENGTH / 2, BLOCK_WIDTH / 2)]

body = s3d.extrude("ParametricBlock", s3d.poly(profile), BLOCK_HEIGHT)
notch = s3d.at(s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_DEPTH, BLOCK_HEIGHT + 1.0),
               x=BLOCK_LENGTH / 2, y=BLOCK_WIDTH / 2 - FLANGE_HEIGHT / 2,
               z=-0.5)
body = s3d.cut(body, notch)
s3d.hole(body, CAVITY_RADIUS * 2, depth=CAVITY_DEPTH)
hole_frames = [s3d.Frame((-BLOCK_LENGTH / 2 + MOUNT_HOLE_OFFSET - FLANGE_LENGTH / 2, -BLOCK_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0)),
               s3d.Frame((BLOCK_LENGTH / 2 - MOUNT_HOLE_OFFSET - FLANGE_LENGTH / 2, -BLOCK_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0)),
               s3d.Frame((-BLOCK_LENGTH / 2 + MOUNT_HOLE_OFFSET - FLANGE_LENGTH / 2, BLOCK_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0)),
               s3d.Frame((BLOCK_LENGTH / 2 - MOUNT_HOLE_OFFSET - FLANGE_LENGTH / 2, BLOCK_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0))]
s3d.hole(body, MOUNT_HOLE_DIA, on=hole_frames)
slot_frames = [s3d.Frame((-BLOCK_LENGTH / 3 - FLANGE_LENGTH / 2, 0, 0)),
               s3d.Frame((-FLANGE_LENGTH / 2, 0, 0)),
               s3d.Frame((BLOCK_LENGTH / 3 - FLANGE_LENGTH / 2, 0, 0))]
slot_tool = s3d.at(s3d.box("front slot cutter", RIB_THICKNESS, RIB_THICKNESS + 1.0, RIB_HEIGHT),
                   y=BLOCK_WIDTH / 2 - RIB_THICKNESS / 2,
                   z=(BLOCK_HEIGHT - RIB_HEIGHT) / 2)
slots = s3d.at(slot_tool, on=slot_frames)
body = s3d.cut(body, slots)
s3d.chamfer(body, CHAMFER_SIZE, edges="all")