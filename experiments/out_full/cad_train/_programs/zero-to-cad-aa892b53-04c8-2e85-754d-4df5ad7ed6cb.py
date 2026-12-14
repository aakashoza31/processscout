import sand3d as s3d

PANEL_RADIUS = 45.0
PANEL_THICKNESS = 5.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 8.0
POCKET_CUT_DEPTH = 6.0
RIB_THICKNESS = 0.8
RIB_HEIGHT = 1.5
BLIND_HOLE_DIAMETER = 2.0
BLIND_HOLE_DEPTH = 4.0
ANGULAR_SPACING = 30.0
TAB_WIDTH = 3.0
TAB_HEIGHT = 2.0
OUTER_WIDTH = POCKET_WIDTH + TAB_WIDTH + 2 * RIB_THICKNESS
OUTER_DEPTH = POCKET_DEPTH * 2 + 2 * RIB_THICKNESS

panel = s3d.at(s3d.cylinder("CurvedPanelWithSockets", 2 * PANEL_RADIUS, PANEL_THICKNESS), x=-OUTER_WIDTH / 2)
rib = s3d.box("rib", OUTER_WIDTH, OUTER_DEPTH, RIB_HEIGHT)
main_tool = s3d.box("main pocket tool", POCKET_WIDTH, POCKET_DEPTH * 2, POCKET_CUT_DEPTH)
frames = s3d.ring(3, PANEL_RADIUS, start=-ANGULAR_SPACING, angle=2 * ANGULAR_SPACING)
frames = [f.move(x=-OUTER_WIDTH / 2) for f in frames]
ribs = s3d.at(rib, on=[f.move(y=OUTER_DEPTH / 2, z=PANEL_THICKNESS) for f in frames])
s3d.join(panel, ribs)
main_frames = [f.move(y=POCKET_DEPTH, z=PANEL_THICKNESS - POCKET_CUT_DEPTH) for f in frames]
s3d.cut(panel, s3d.at(main_tool, on=main_frames))
hole_frames = [f.move(x=POCKET_WIDTH / 2, y=POCKET_DEPTH, z=PANEL_THICKNESS) for f in frames]
s3d.hole(panel, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames)