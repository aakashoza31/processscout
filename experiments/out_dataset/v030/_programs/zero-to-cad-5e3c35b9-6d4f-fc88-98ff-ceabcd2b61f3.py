import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
RIB_THICKNESS = 1.0
RIB_SPACING = 8.0
RIB_MARGIN = 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
EDGE_CHAMFER = 0.2
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 3.0
BOLT_HOLE_DIA = 4.0
TAB_THICKNESS = 4.0
TAB_WIDTH = 20.0
TAB_HEIGHT = OUTER_HEIGHT - 2 * RIB_MARGIN
BRIDGE_WIDTH = RIB_THICKNESS * 2
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
CUTTER_DEPTH = OUTER_HEIGHT + TAB_HEIGHT + PLATE_THICKNESS

base = s3d.extrude("Base plate", s3d.ellipse(OUTER_WIDTH, OUTER_HEIGHT), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, BOLT_HOLE_DIA, depth=CUTTER_DEPTH, on=(0, 0))
bridge = s3d.at(s3d.box("Bridge", TAB_THICKNESS, BRIDGE_WIDTH, PLATE_THICKNESS), x=OUTER_WIDTH / 2 + TAB_THICKNESS / 2 - 0.5)
tab = s3d.at(s3d.box("Mounting tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=OUTER_WIDTH / 2 + TAB_THICKNESS / 2, z=-TAB_HEIGHT / 2)
s3d.join(base, bridge, tab)
# Side-face holes are normal to X; the two cuts are at the tab's quarter-height stations.
tab_holes = s3d.ring(2, TAB_HEIGHT / 4, start=90, angle=180, on=s3d.local(base, OUTER_WIDTH / 2 + TAB_THICKNESS / 2, 0, -TAB_HEIGHT / 2, ry=90))
s3d.hole(base, HOLE_DIAMETER, depth=CUTTER_DEPTH, on=tab_holes)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("bottom"))
# The source grid retains the qualifying locations of its rectangular lattice.
vents = [(-12, -12), (0, -12), (12, -12), (-12, 0), (0, 0), (12, 0), (-12, 12), (0, 12), (12, 12)]
s3d.hole(base, HOLE_DIAMETER, on=vents)
