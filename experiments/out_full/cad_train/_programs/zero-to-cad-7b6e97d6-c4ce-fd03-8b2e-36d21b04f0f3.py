import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 3.0
POCKET_TAB_HEIGHT = 5.0
HOLE_DIAMETER = 9.0
HOLE_SPACING = 15.0
NUM_HOLES = 5
EDGE_CHAMFER = 0.8
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0
HOLE_EDGE_OFFSET = 10.0
POCKET_ARC_OFFSET = 2.0

panel = s3d.at(s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), z=2.0)
s3d.chamfer(panel, EDGE_CHAMFER)
pocket_profile = s3d.poly([
    (-POCKET_WIDTH / 2, -POCKET_HEIGHT / 2),
    (POCKET_WIDTH / 2, -POCKET_HEIGHT / 2),
    (POCKET_WIDTH / 2, POCKET_HEIGHT / 2 - POCKET_TAB_HEIGHT),
    s3d.arc(center=(POCKET_WIDTH / 2, POCKET_HEIGHT / 2 - POCKET_TAB_HEIGHT), r=POCKET_ARC_OFFSET, start=0, end=90),
    (-POCKET_WIDTH / 2, POCKET_HEIGHT / 2),
])
pocket_tool = s3d.at(s3d.extrude("pocket_tool", pocket_profile, POCKET_DEPTH * 2), z=PANEL_THICKNESS / 2 + 2.0 - POCKET_DEPTH)
s3d.cut(panel, pocket_tool)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(x=-PANEL_WIDTH / 2 + HOLE_EDGE_OFFSET))
rib_x = -PANEL_WIDTH / 2 + RIB_WIDTH / 2 + HOLE_EDGE_OFFSET / 2
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, x=rib_x, z=0)
rib_mirrored = s3d.at(s3d.copy(rib), z=PANEL_THICKNESS + RIB_THICKNESS)
s3d.join(panel, rib, rib_mirrored)
