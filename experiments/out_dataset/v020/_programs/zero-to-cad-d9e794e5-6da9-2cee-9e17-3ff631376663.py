import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
SPLIT_GAP = 2.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 6.0
CENTRAL_BORE_DIAMETER = 10.0
CHAMFER_DISTANCE = 0.5
OVERLAP = 0.5
base = s3d.extrude("split_ring_with_tab", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.at(base, x=-1.75, z=3)
s3d.hole(base, INNER_DIAMETER)
slot = s3d.at(s3d.box("split_slot", OUTER_DIAMETER, SPLIT_GAP, THICKNESS), x=-1.75, z=3)
s3d.cut(base, slot)
tab = s3d.box("snap_tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=39.75, z=0)
s3d.join(base, tab)