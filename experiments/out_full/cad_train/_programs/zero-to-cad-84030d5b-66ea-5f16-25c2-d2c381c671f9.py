import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING_X = 40.0
MOUNT_HOLE_SPACING_Y = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 8.0
RECESS_DIAMETER = 20.0
RECESS_DEPTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.5
POCKET_MARGIN = 10.0
POCKET_DEPTH = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 5.0
BOOLEAN_EXTRA_DEPTH = 1.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, CHAMFER_DISTANCE)
rib_z = BLOCK_HEIGHT - RIB_HEIGHT / 2
side_ribs = s3d.at(s3d.box("Side rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * MOUNT_HOLE_SPACING_Y, RIB_HEIGHT), z=rib_z)
side_ribs = s3d.at(side_ribs, on=s3d.grid(2, 1, BLOCK_LENGTH - RIB_THICKNESS))
transverse_ribs = s3d.at(s3d.box("Transverse rib", BLOCK_LENGTH - 2 * RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=rib_z)
transverse_ribs = s3d.at(transverse_ribs, on=s3d.grid(1, 2, 0, RIB_SPACING))
s3d.join(part, side_ribs, transverse_ribs)
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT + BOOLEAN_EXTRA_DEPTH, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y).move(z=0))
recess = s3d.cylinder("Recess cutter", RECESS_DIAMETER, RECESS_DEPTH)
s3d.fillet(recess, FILLET_RADIUS)
recess = s3d.at(recess, z=BLOCK_HEIGHT - RECESS_DEPTH)
s3d.cut(part, recess)
s3d.hole(part, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=(0, 0))
s3d.pocket(part, s3d.rect(BLOCK_LENGTH - 2 * POCKET_MARGIN, BLOCK_WIDTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=part.face("bottom"))
slot = s3d.box("Slot cutter", SLOT_LENGTH, BLOCK_HEIGHT + BOOLEAN_EXTRA_DEPTH, SLOT_WIDTH)
slot = s3d.at(slot, x=0, y=BLOCK_WIDTH / 2 - (BLOCK_HEIGHT + BOOLEAN_EXTRA_DEPTH) / 2 + BOOLEAN_EXTRA_DEPTH / 2, z=SLOT_OFFSET)
s3d.cut(part, slot)