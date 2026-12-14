import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 6.0
RIB_COUNT = 12
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
VENT_OUTER_DIAMETER = 40.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_LENGTH = 8.0
VENT_SLOT_COUNT = 16
TAB_WIDTH = 10.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = 2.0
TAB_FLEX_THICKNESS = 0.8
TAB_FLEX_LENGTH = 12.0
CHAMFER_SIZE = 0.5

base = s3d.cylinder("Parametric vented disc", OUTER_DIAMETER, THICKNESS)
vent_tool = s3d.extrude("vent slot tool", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, chamfer=CHAMFER_SIZE), THICKNESS * 3, both=True)
vent_tool = s3d.at(vent_tool, z=THICKNESS / 2)
s3d.cut(base, s3d.at(vent_tool, on=s3d.ring(VENT_SLOT_COUNT, VENT_OUTER_DIAMETER / 2)))
ribs = s3d.at(s3d.box("perimeter rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, s3d.at(ribs, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_HEIGHT / 2)))
tab_center_x = OUTER_DIAMETER / 2 + TAB_THICKNESS / 2
tab = s3d.at(s3d.box("snap-fit tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=tab_center_x)
flex_tool = s3d.at(s3d.box("tab flex groove cutter", TAB_FLEX_LENGTH, TAB_FLEX_THICKNESS, TAB_THICKNESS * 2), x=tab_center_x + (-TAB_WIDTH / 2 + TAB_FLEX_LENGTH / 2), z=TAB_THICKNESS / 2)
s3d.cut(tab, flex_tool)
s3d.join(base, tab)