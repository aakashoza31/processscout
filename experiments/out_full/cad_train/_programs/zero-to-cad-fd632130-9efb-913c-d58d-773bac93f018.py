import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 4.0
SLOT_WIDTH = 0.5
SLOT_LENGTH = 6.0
SLOT_SPACING_X = 8.0
SLOT_SPACING_Y = 8.0
EDGE_MARGIN = 8.0
CHAMFER_DISTANCE = 0.3
SNAP_TAB_WIDTH = 1.0
SNAP_HEIGHT = 3.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 1.0

base = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slots = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_THICKNESS + SNAP_HEIGHT)
slots = s3d.at(slots, z=-RIB_THICKNESS)
s3d.cut(base, s3d.at(slots, on=s3d.grid(9, 6, SLOT_SPACING_X, SLOT_SPACING_Y)))
rib = s3d.box("underside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, z=-RIB_THICKNESS)
s3d.join(base, rib)
ring_outer = s3d.box("snap ring", PLATE_WIDTH + 2 * SNAP_TAB_WIDTH, PLATE_HEIGHT + 2 * SNAP_TAB_WIDTH, SNAP_HEIGHT)
ring_outer = s3d.at(ring_outer, z=PLATE_THICKNESS)
ring_inner = s3d.box("ring opening tool", PLATE_WIDTH, PLATE_HEIGHT, SNAP_HEIGHT + 2)
ring_inner = s3d.at(ring_inner, z=PLATE_THICKNESS - 1)
s3d.cut(ring_outer, ring_inner)
s3d.chamfer(ring_outer, CHAMFER_DISTANCE, edges="top")
s3d.join(base, ring_outer)