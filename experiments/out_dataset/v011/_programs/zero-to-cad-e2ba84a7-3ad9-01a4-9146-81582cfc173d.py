import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
TAB_WIDTH = 12.0
TAB_EXTENSION = 8.0
TAB_HEIGHT = THICKNESS
TAB_OVERLAP = 0.3
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_DEPTH = 6.0
FILLET_RADIUS = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
hole_offset = inner_radius + (outer_radius - inner_radius) / 2
ring = s3d.at(s3d.extrude("ring", s3d.circle(OUTER_DIAMETER), THICKNESS), z=THICKNESS / 2)
s3d.hole(ring, INNER_DIAMETER)
tab_center_x = outer_radius - TAB_OVERLAP + TAB_EXTENSION / 2
tab = s3d.at(s3d.box("tab", TAB_EXTENSION, TAB_WIDTH, TAB_HEIGHT), x=tab_center_x)
s3d.fillet(tab, FILLET_RADIUS, edges="top")
s3d.join(ring, tab)
s3d.hole(ring, CLEARANCE_HOLE_DIAMETER, depth=CLEARANCE_HOLE_DEPTH, on=(hole_offset, 0))
s3d.transform(ring, x=-outer_radius / 2 + TAB_OVERLAP / 2)