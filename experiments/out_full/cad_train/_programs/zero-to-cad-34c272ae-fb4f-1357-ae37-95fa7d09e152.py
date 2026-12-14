import sand3d as s3d

SLAB_LENGTH = 80.0
SLAB_WIDTH = 80.0
SLAB_THICKNESS = 10.0
RIB_OUTER_OFFSET = 3.0
RIB_HEIGHT = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DEPTH = 0.5
HOLE_DIAMETER = 3.0
HOLE_OFFSET = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = SLAB_THICKNESS
NUM_SLOTS = 2
SLOT_START_X = HOLE_OFFSET + 20.0
SLOT_SPACING = 20.0

plate = s3d.extrude("plate", s3d.rect(SLAB_LENGTH, SLAB_WIDTH), SLAB_THICKNESS)
rib_profile = s3d.offset(s3d.rect(SLAB_LENGTH, SLAB_WIDTH), RIB_OUTER_OFFSET)
rib = s3d.extrude("peripheral rib", rib_profile, RIB_HEIGHT)
s3d.cut(rib, s3d.extrude("rib opening", s3d.rect(SLAB_LENGTH, SLAB_WIDTH), RIB_HEIGHT))
s3d.join(plate, rib)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DEPTH, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET), (SLAB_LENGTH - HOLE_OFFSET, HOLE_OFFSET), (HOLE_OFFSET, SLAB_WIDTH - HOLE_OFFSET), (SLAB_LENGTH - HOLE_OFFSET, SLAB_WIDTH - HOLE_OFFSET)])
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + SLAB_THICKNESS)
s3d.cut(plate, s3d.at(slot, x=SLOT_START_X, y=SLAB_WIDTH / 2, z=-SLAB_THICKNESS), s3d.at(s3d.copy(slot), x=SLOT_START_X + SLOT_SPACING, y=SLAB_WIDTH / 2, z=-SLAB_THICKNESS))