import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
CORNER_RADIUS = 5.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 20.0
POCKET_FILLET_RADIUS = 3.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 40.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
SIDE_SLOT_WIDTH = 10.0
SIDE_SLOT_DEPTH = 5.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.fillet(base, CORNER_RADIUS, edges="all")
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
pocket = s3d.cylinder("pocket tool", POCKET_DIAMETER, POCKET_DEPTH + CORNER_RADIUS)
pocket = s3d.fillet(pocket, POCKET_FILLET_RADIUS, edges="all")
pocket = s3d.at(pocket, z=-CORNER_RADIUS)
s3d.cut(base, pocket)
slot = s3d.box("side slot tool", SIDE_SLOT_DEPTH + CORNER_RADIUS, SIDE_SLOT_WIDTH, BLOCK_HEIGHT/2)
slot = s3d.at(slot, x=BLOCK_LENGTH/2, z=BLOCK_HEIGHT/4)
s3d.cut(base, slot)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, BLOCK_WIDTH/2, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=BLOCK_HEIGHT)
s3d.join(base, ribs)