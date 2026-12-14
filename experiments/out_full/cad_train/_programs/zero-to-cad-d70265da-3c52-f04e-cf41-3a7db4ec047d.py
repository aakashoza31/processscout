import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 8.0
CORNER_RADIUS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
RIB_EDGE_MARGIN = 10.0
VENT_HOLE_RADIUS = 15.0
VENT_MARGIN = 8.0
SMALL_HOLE_DIAMETER = 4.0
SMALL_HOLE_SPACING = 8.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 6.0
CHAMFER_DIST = 1.0

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, r=CORNER_RADIUS), COVER_THICKNESS)
cover = s3d.at(cover, x=-6)
s3d.chamfer(cover, CHAMFER_DIST, edges="top bottom")
s3d.hole(cover, 2 * VENT_HOLE_RADIUS)
rib_count = int((COVER_LENGTH - 2 * RIB_EDGE_MARGIN) / RIB_SPACING) + 1
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, COVER_WIDTH - 2 * RIB_EDGE_MARGIN), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-6, z=COVER_THICKNESS))
s3d.join(cover, ribs)
tab = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=40, y=0, z=(COVER_THICKNESS-TAB_HEIGHT)/2)
s3d.join(cover, tab)