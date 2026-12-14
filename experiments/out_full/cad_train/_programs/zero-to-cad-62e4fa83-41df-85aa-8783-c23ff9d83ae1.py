import sand3d as s3d
PANEL_WIDTH = 100.0
PANEL_HEIGHT = 70.0
PANEL_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
RIB_OFFSET_X = 15.0
RIB_OFFSET_Y = 10.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_COUNT = 5
BOLT_HOLE_SPACING = 12.0
BOLT_EDGE_MARGIN = 10.0
BOLT_ROW_Y_OFFSET = -20.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 14.0
SLOT_COUNT = 3
SLOT_EDGE_MARGIN = 8.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 2.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="bottom")
slot_x = PANEL_WIDTH / 2 - SLOT_EDGE_MARGIN - SLOT_WIDTH / 2
slot_y = -PANEL_HEIGHT / 2 + SLOT_SPACING
s3d.pocket(panel, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PANEL_THICKNESS, on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(x=slot_x, y=slot_y))
rib_x = -PANEL_WIDTH / 2 + RIB_OFFSET_X + RIB_WIDTH / 2
rib_y = -PANEL_HEIGHT / 2 + RIB_OFFSET_Y + RIB_HEIGHT / 2
rib_profile = s3d.poly([(rib_x-RIB_WIDTH/2, rib_y), (rib_x+RIB_WIDTH/2, rib_y), (rib_x+RIB_WIDTH/2, rib_y+RIB_HEIGHT), s3d.arc(center=(rib_x, rib_y+RIB_HEIGHT+5-RIB_WIDTH/4), r=RIB_WIDTH/2+5, start=-45, end=-135), (rib_x-RIB_WIDTH/2, rib_y+RIB_HEIGHT)])
rib = s3d.extrude("Rib", rib_profile, RIB_THICKNESS, on=panel.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, rib, boss)