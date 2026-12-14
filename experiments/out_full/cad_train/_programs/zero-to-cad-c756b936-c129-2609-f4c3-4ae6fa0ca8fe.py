import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 60
THICKNESS = 8
TAB_WIDTH = 10
TAB_HEIGHT = 30

ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=INNER_DIAMETER / 2 + TAB_WIDTH / 2)
s3d.join(ring, tab)