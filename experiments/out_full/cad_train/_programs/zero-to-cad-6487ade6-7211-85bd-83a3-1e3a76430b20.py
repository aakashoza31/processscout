import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
CIRCULAR_CUTOUT_RADIUS = 15.0
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_SPACING = (PANEL_WIDTH - 20.0) / (9 - 1)
CLEARANCE_HOLE_Y = -PANEL_HEIGHT / 4.0
CONNECTOR_SLOT_WIDTH = 12.0
CONNECTOR_SLOT_HEIGHT = 4.0
CONNECTOR_SLOT_SPACING = 20.0
NUM_CONNECTOR_SLOTS = 2
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_OFFSET_Y = -PANEL_HEIGHT / 2.0 + RIB_HEIGHT / 2.0 + 5.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 5.0

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
panel = s3d.hole(panel, 2 * CIRCULAR_CUTOUT_RADIUS)
panel = s3d.hole(panel, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(9, 1, CLEARANCE_HOLE_SPACING).move(y=CLEARANCE_HOLE_Y))
slot_y = PANEL_HEIGHT / 2.0 - CONNECTOR_SLOT_HEIGHT / 2.0 - 5.0
slot_centres = s3d.grid(NUM_CONNECTOR_SLOTS, 1, CONNECTOR_SLOT_SPACING).move(x=-PANEL_WIDTH / 2.0 + CONNECTOR_SLOT_SPACING, y=slot_y)
panel = s3d.pocket(panel, s3d.rect(CONNECTOR_SLOT_WIDTH, CONNECTOR_SLOT_HEIGHT), depth=PANEL_THICKNESS, on=slot_centres)
notch_x = PANEL_WIDTH / 2.0 - NOTCH_WIDTH / 2.0
notch_rect = s3d.at(s3d.box("notch rectangle", NOTCH_WIDTH, NOTCH_HEIGHT, PANEL_THICKNESS), x=notch_x)
notch_round = s3d.at(s3d.cylinder("notch round", NOTCH_WIDTH, PANEL_THICKNESS), x=notch_x)
notch_tool = s3d.join(notch_rect, notch_round)
panel = s3d.cut(panel, notch_tool)
rib_base = s3d.at(s3d.box("rib base", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS - CHAMFER_DISTANCE), y=RIB_OFFSET_Y, z=PANEL_THICKNESS)
rib_bevel = s3d.at(s3d.extrude("rib bevel", s3d.rect(RIB_WIDTH, RIB_HEIGHT), CHAMFER_DISTANCE, taper=45), y=RIB_OFFSET_Y, z=PANEL_THICKNESS + RIB_THICKNESS - CHAMFER_DISTANCE)
rib = s3d.join(rib_base, rib_bevel)
panel = s3d.join(panel, rib)