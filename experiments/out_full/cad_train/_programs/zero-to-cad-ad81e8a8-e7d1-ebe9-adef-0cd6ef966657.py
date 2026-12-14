import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 8.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 24.0
RIB_SPACING = 10.0
RIB_PROTRUDE = 2.0
CENTRAL_BORE_DIA = 12.0
CHAMFER_DIST = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET = 10.0
SLOT_LENGTH = 48.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 2.0

base = s3d.box("base", LENGTH, WIDTH, THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="top")
s3d.hole(base, CENTRAL_BORE_DIA)
rib_count = int((LENGTH - RIB_WIDTH) / RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_PROTRUDE), on=s3d.grid(rib_count, 1, RIB_SPACING), z=THICKNESS)
s3d.join(base, ribs)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), z=THICKNESS + RIB_PROTRUDE - SLOT_DEPTH)
s3d.cut(base, slot)
mount_frames = [s3d.Frame((-LENGTH / 2 + MOUNT_OFFSET, 0, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((LENGTH / 2 - MOUNT_OFFSET, 0, THICKNESS / 2), normal=(0, 1, 0))]
s3d.hole(base, MOUNT_HOLE_DIA, on=mount_frames)