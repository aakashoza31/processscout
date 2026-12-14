import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 5.0
MARGIN = 5.0
CLEARANCE_HOLE_DIAMETER = 7.0
HOLE_COUNT = 6
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 8.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIAMETER = 4.0

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH)
slot_y = -PANEL_HEIGHT / 2 + MARGIN + SLOT_HEIGHT / 2
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PANEL_THICKNESS * 2), y=slot_y, z=-PANEL_THICKNESS / 2)
s3d.cut(panel, slot_tool)
hole_spacing = (PANEL_WIDTH - 2 * MARGIN) / (HOLE_COUNT - 1)
s3d.hole(panel, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, hole_spacing))
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * MARGIN, PANEL_HEIGHT - 2 * MARGIN))
rib_count = int((PANEL_WIDTH - 2 * MARGIN) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Reinforcement rib", RIB_THICKNESS, RIB_HEIGHT, PANEL_THICKNESS), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-5))
s3d.join(panel, ribs)