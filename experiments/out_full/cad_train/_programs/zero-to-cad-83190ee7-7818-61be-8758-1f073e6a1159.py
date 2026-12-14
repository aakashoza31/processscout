import sand3d as s3d

HINGE_RADIUS = 8.0
PIN_LENGTH = 30.0
LEAF_THICKNESS = 6.0
LEAF_HEIGHT = 20.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = LEAF_THICKNESS - 2.0
CHAMFER_DIST = 0.8
MOUNT_HOLE_DIA = 4.0
HOLE_SPACING = 15.0
BORE_DIA = 3.0
SLOT_CUTTER_DEPTH = LEAF_THICKNESS + 2.0
BORE_CUTTER_DEPTH = PIN_LENGTH + LEAF_HEIGHT
MOUNT_CUTTER_LENGTH = 2.0 * (HINGE_RADIUS + LEAF_THICKNESS + 1.0)

pin = s3d.cylinder("pin", 2 * HINGE_RADIUS, PIN_LENGTH)
leaf = s3d.cylinder("leaf", 2 * (HINGE_RADIUS + LEAF_THICKNESS), LEAF_HEIGHT)
s3d.join(leaf, s3d.at(pin))
slot = s3d.at(s3d.box("slot cutter", PIN_LENGTH, SLOT_DEPTH, SLOT_WIDTH), y=HINGE_RADIUS + LEAF_THICKNESS / 2.0, z=LEAF_HEIGHT / 2.0 - SLOT_WIDTH / 2.0)
s3d.cut(leaf, slot)
bore = s3d.at(s3d.cylinder("bore cutter", BORE_DIA, BORE_CUTTER_DEPTH), y=HINGE_RADIUS + LEAF_THICKNESS / 2.0, z=LEAF_HEIGHT / 2.0)
s3d.cut(leaf, bore)
mount_frames = [s3d.Frame((0, 0, LEAF_HEIGHT / 2.0 - HOLE_SPACING / 2.0), normal=(1, 0, 0)), s3d.Frame((0, 0, LEAF_HEIGHT / 2.0 + HOLE_SPACING / 2.0), normal=(1, 0, 0))]
s3d.hole(leaf, MOUNT_HOLE_DIA, on=mount_frames)
s3d.chamfer(leaf, CHAMFER_DIST, angle=30)
