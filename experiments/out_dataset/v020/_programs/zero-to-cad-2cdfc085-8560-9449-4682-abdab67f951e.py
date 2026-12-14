import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
HUB_DIAMETER = 40.0
HUB_HEIGHT = 12.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 4.0
TAB_OVERLAP = 0.5
TAB_HOLE_DIAMETER = 4.0
HOLE_OFFSET = 8.0
CHAMFER_SIZE = 0.5

pulley_radius = PULLEY_DIAMETER / 2
hub_z = (PULLEY_WIDTH - HUB_HEIGHT) / 2
rib_center_radius = HUB_DIAMETER / 2 + RIB_HEIGHT / 2
tab_center_x = pulley_radius - TAB_OVERLAP + TAB_THICKNESS / 2

part = s3d.cylinder("pulley", PULLEY_DIAMETER, PULLEY_WIDTH)
s3d.join(part, s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=hub_z))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, HUB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_center_radius), anchor="-Z")
s3d.join(part, ribs)
groove = s3d.at(s3d.box("belt groove cutter", pulley_radius - GROOVE_DEPTH, GROOVE_WIDTH, GROOVE_DEPTH), z=PULLEY_WIDTH - GROOVE_DEPTH)
s3d.cut(part, groove)
tab_bottom_height = TAB_WIDTH - CHAMFER_SIZE
tab = s3d.extrude("mounting tab", s3d.rect(TAB_THICKNESS, TAB_HEIGHT), tab_bottom_height)
tab_top = s3d.at(s3d.extrude("tab top", s3d.rect(TAB_THICKNESS - 2 * CHAMFER_SIZE, TAB_HEIGHT - 2 * CHAMFER_SIZE), CHAMFER_SIZE), z=tab_bottom_height)
s3d.join(tab, tab_top)
tab = s3d.at(tab, x=tab_center_x)
s3d.join(part, tab)