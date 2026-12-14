import sand3d as s3d
PANEL_WIDTH = 100.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 40.0
RIB_THICKNESS = PANEL_THICKNESS
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 18.0
NUM_SLOTS = 5
MARGIN = 8.0
CHAMFER_DISTANCE = 0.5
base = s3d.at(s3d.extrude("BasePlate", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_DISTANCE), PANEL_THICKNESS), y=-RIB_WIDTH / 2)
rib = s3d.at(s3d.extrude("SideRib", s3d.rect(RIB_HEIGHT, RIB_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_THICKNESS), y=PANEL_HEIGHT / 2 + RIB_WIDTH / 2 - RIB_WIDTH / 2)
s3d.join(base, rib)
slot_center_x = -PANEL_WIDTH / 2 + MARGIN + SLOT_LENGTH / 2
slot_start_x = slot_center_x - SLOT_SPACING * (NUM_SLOTS - 1) / 2
cutter = s3d.extrude("SlotCutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PANEL_THICKNESS * 2)
cutters = s3d.at(cutter, x=slot_start_x, y=-RIB_WIDTH / 2, z=-PANEL_THICKNESS / 2, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING))
s3d.cut(base, cutters)
