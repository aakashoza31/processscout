import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 3.0
HOLE_DIAMETER = 9.0
HOLE_SPACING = 12.0
NUM_HOLES = 6
FILLET_RADIUS = 4.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 10.0
CORNER_INSET = 10.0
BOOLEAN_EXTRA_DEPTH = PANEL_THICKNESS + RIB_HEIGHT

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=FILLET_RADIUS), PANEL_THICKNESS, both=True)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BOOLEAN_EXTRA_DEPTH, both=True)
slot = s3d.at(slot, y=PANEL_HEIGHT / 4)
s3d.cut(panel, slot)
corner_x = PANEL_WIDTH / 2 - CORNER_INSET
corner_y = PANEL_HEIGHT / 2 - CORNER_INSET
corner_slot = s3d.extrude("corner slot cutter", s3d.slot(20.0, 10.0), BOOLEAN_EXTRA_DEPTH, both=True)
corner_slot = s3d.at(corner_slot, x=corner_x, y=corner_y)
s3d.cut(panel, corner_slot)
rib = s3d.box("rib", RIB_THICKNESS, PANEL_WIDTH / 2, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_OFFSET, y=-PANEL_HEIGHT / 3, z=-PANEL_THICKNESS / 2 - RIB_HEIGHT)
s3d.join(panel, rib)
