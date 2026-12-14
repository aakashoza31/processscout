import sand3d as s3d
OUTER_DIA = 80
INNER_DIA = 70
COVER_HEIGHT = 10
TAB_WIDTH = 12
TAB_HEIGHT = 10
POCKET_WIDTH = 30
POCKET_LENGTH = 40
POCKET_DEPTH = 5
RIB_WIDTH = 20
RIB_LENGTH = 40
RIB_HEIGHT = 2
CHAMFER_DIST = 1
FILLET_RADIUS = 0.5

cover = s3d.extrude("cover", s3d.circle(OUTER_DIA), COVER_HEIGHT)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, COVER_HEIGHT), x=OUTER_DIA / 2)
s3d.join(cover, tab)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.chamfer(cover, CHAMFER_DIST, edges="side")
s3d.fillet(cover, FILLET_RADIUS, edges="top")