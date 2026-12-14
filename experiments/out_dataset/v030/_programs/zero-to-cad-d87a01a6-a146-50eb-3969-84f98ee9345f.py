import sand3d as s3d
OUTER_RADIUS = 25.0
INNER_RADIUS = 20.0
THICKNESS = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 3.0
SPLIT_WIDTH = 2.0
FILLET_RADIUS = 1.0
CHAMFER = 0.5
TAB_RADIUS = 1.5
TAB_HEIGHT = 4.0
ring = s3d.revolve("ring", [(OUTER_RADIUS, 0), (OUTER_RADIUS, THICKNESS), (INNER_RADIUS + RIB_HEIGHT, THICKNESS), (INNER_RADIUS + RIB_HEIGHT, THICKNESS - RIB_WIDTH), (INNER_RADIUS, THICKNESS - RIB_WIDTH), (INNER_RADIUS, 0)])
s3d.fillet(ring, FILLET_RADIUS, edges="top")
slot = s3d.at(s3d.box("split slot", OUTER_RADIUS * 2, SPLIT_WIDTH, THICKNESS + 2.0), z=-1.0)
s3d.cut(ring, slot)
s3d.chamfer(ring, CHAMFER, edges="cut")
tab = s3d.at(s3d.cylinder("locking tab", TAB_RADIUS * 2, TAB_HEIGHT), x=OUTER_RADIUS)
s3d.join(ring, tab)