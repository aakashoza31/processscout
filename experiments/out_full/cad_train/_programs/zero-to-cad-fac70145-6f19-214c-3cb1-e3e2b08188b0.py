import sand3d as s3d
OUTER_RADIUS_START = 45.0
OUTER_RADIUS_END = 30.0
HEIGHT_TOTAL = 60.0
SECTION_COUNT = 5
CENTRAL_BORE_RADIUS = 12.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 10.0
TAB_LENGTH = 15.0
TAB_HEIGHT = 10.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = HEIGHT_TOTAL * 0.6

body = s3d.loft("OuterLoft",
    s3d.at(s3d.circle(OUTER_RADIUS_START * 2), z=0),
    s3d.at(s3d.circle(OUTER_RADIUS_START * 2 - (OUTER_RADIUS_START - OUTER_RADIUS_END) * 2 * 0.25), z=15),
    s3d.at(s3d.circle(OUTER_RADIUS_START * 2 - (OUTER_RADIUS_START - OUTER_RADIUS_END) * 2 * 0.5), z=45),
    s3d.at(s3d.circle(OUTER_RADIUS_START * 2 - (OUTER_RADIUS_START - OUTER_RADIUS_END) * 2 * 0.75), z=90),
    s3d.at(s3d.circle(OUTER_RADIUS_END * 2), z=150))
tab = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), TAB_HEIGHT)
tabs = s3d.at(tab, x=OUTER_RADIUS_END + TAB_LENGTH / 2, z=HEIGHT_TOTAL / 2 + TAB_HEIGHT / 2)
tabs = [tabs, s3d.transform(s3d.copy(tabs), rz=90), s3d.transform(s3d.copy(tabs), rz=180), s3d.transform(s3d.copy(tabs), rz=270)]
s3d.join(body, tabs)
bore = s3d.at(s3d.cylinder("CentralBore", CENTRAL_BORE_RADIUS * 2, HEIGHT_TOTAL + 2), z=-(HEIGHT_TOTAL + 2) / 2)
s3d.cut(body, bore)
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, x=CENTRAL_BORE_RADIUS + RIB_WIDTH / 2 + RIB_THICKNESS / 2)
ribs = [rib, s3d.transform(s3d.copy(rib), rz=90), s3d.transform(s3d.copy(rib), rz=180), s3d.transform(s3d.copy(rib), rz=270)]
s3d.join(body, ribs)
s3d.fillet(body, FILLET_RADIUS, edges="side")