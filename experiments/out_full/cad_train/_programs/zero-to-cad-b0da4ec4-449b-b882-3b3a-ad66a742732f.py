import sand3d as s3d

OUTER_D = 90.5
INNER_D = 70
HEIGHT = 16
TAB_WIDTH = 20
TAB_DEPTH = 5
TAB_HEIGHT = 4

ring = s3d.extrude("ring", s3d.circle(OUTER_D), HEIGHT)
s3d.hole(ring, INNER_D)
tab = s3d.box("tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, x=0, y=-OUTER_D / 2 + TAB_DEPTH / 2, z=HEIGHT)
s3d.join(ring, tab)