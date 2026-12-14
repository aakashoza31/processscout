import sand3d as s3d

OUTER_D = 59.98
INNER_D = 54.0
HEIGHT = 15.0
TAB_LENGTH = 11.0
TAB_WIDTH = 5.0
TAB_HEIGHT = 3.0

body = s3d.extrude("band", s3d.circle(OUTER_D), HEIGHT)
inner = s3d.extrude("opening", s3d.circle(INNER_D), HEIGHT)
s3d.cut(body, inner)
tab = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=OUTER_D / 2 + TAB_LENGTH / 2 - 0.02, z=HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(body, tab)
s3d.chamfer(body, 0.6, edges="top")