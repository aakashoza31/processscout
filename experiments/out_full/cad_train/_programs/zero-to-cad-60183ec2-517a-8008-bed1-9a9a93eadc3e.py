import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT_Z = 60.0
PANEL_THICKNESS_Y = 6.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 2.0
SLOT_COUNT = 5
SLOT_MARGIN = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_MARGIN = 10.0
RIB_HEIGHT_Z = 30.0
RIB_THICKNESS = 1.0
HOLE_DIA = 3.0
HOLE_SPACING_X = 40.0
HOLE_OFFSET_Z = 10.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_THICKNESS_Y), PANEL_HEIGHT_Z)
panel = s3d.at(panel, y=PANEL_THICKNESS_Y / 12)
s3d.fillet(panel, FILLET_RADIUS, edges="top")
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="bottom")
slot_spacing = (PANEL_WIDTH - 2 * SLOT_MARGIN - SLOT_COUNT * SLOT_WIDTH) / (SLOT_COUNT - 1)
slot_pitch = SLOT_WIDTH + slot_spacing
slots = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, PANEL_THICKNESS_Y + 2 * PANEL_THICKNESS_Y), SLOT_HEIGHT), on=s3d.grid(SLOT_COUNT, 1, slot_pitch), y=PANEL_THICKNESS_Y / 12, z=PANEL_HEIGHT_Z / 2 - SLOT_HEIGHT / 2)
s3d.cut(panel, slots)
rib = s3d.box("rib", PANEL_WIDTH - 2 * RIB_MARGIN, RIB_THICKNESS, RIB_HEIGHT_Z)
rib = s3d.at(rib, y=-PANEL_THICKNESS_Y / 2 - RIB_THICKNESS / 2 + PANEL_THICKNESS_Y / 12, z=PANEL_HEIGHT_Z / 2 - RIB_HEIGHT_Z / 2)
s3d.join(panel, rib)