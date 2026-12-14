import sand3d as s3d

GUIDE_WIDTH = 80.0
GUIDE_DEPTH = 30.0
GUIDE_HEIGHT = 10.0
BASE_THICKNESS = 3.0
SLOT_WIDTH = 15.0
BRIDGE_WIDTH = 4.0
CHAMFER = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 10.0
MOUNT_HOLE_DEPTH = 2.0

base = s3d.box("Guide", GUIDE_WIDTH, GUIDE_DEPTH, BASE_THICKNESS)
lip = s3d.at(s3d.box("Central guide lip", GUIDE_WIDTH - 10, SLOT_WIDTH, GUIDE_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, lip)
slot = s3d.at(s3d.box("Split slot cutter", SLOT_WIDTH, GUIDE_DEPTH - BRIDGE_WIDTH, GUIDE_HEIGHT + BASE_THICKNESS), y=BRIDGE_WIDTH / 2, z=BASE_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER, edges="top")
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, GUIDE_DEPTH - 2, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(base, ribs)
hole_frames = [s3d.Frame((-GUIDE_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0, BASE_THICKNESS / 2 + MOUNT_HOLE_OFFSET), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((GUIDE_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0, BASE_THICKNESS / 2 + MOUNT_HOLE_OFFSET), normal=(0, -1, 0), up=(0, 0, 1))]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=hole_frames)