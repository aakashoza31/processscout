import sand3d as s3d

BASE_DIAMETER = 60.0
BASE_HEIGHT = 20.0
SHOULDER_DIAMETER = 80.0
SHOULDER_HEIGHT = 10.0
FILLET_RADIUS = 3.0
CENTRAL_HOLE_DIAMETER = 20.0
CENTRAL_HOLE_DEPTH = 25.0
TAB_LENGTH = 15.0
TAB_THICKNESS = 10.0
TAB_HEIGHT = 20.0
TAB_HOLE_DIAMETER = 8.0
TAB_EDGE_FILLET = 0.5
OVERLAP = 0.5

body = s3d.extrude("base", s3d.circle(BASE_DIAMETER), BASE_HEIGHT)
shoulder = s3d.at(s3d.extrude("shoulder", s3d.circle(SHOULDER_DIAMETER), SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, shoulder)
s3d.fillet(body, FILLET_RADIUS, edges="all")
s3d.hole(body, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=s3d.local(body, z=BASE_HEIGHT + SHOULDER_HEIGHT))
tab_center_x = SHOULDER_DIAMETER / 2 - OVERLAP
tab_center_z = BASE_HEIGHT + SHOULDER_HEIGHT / 2
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_THICKNESS, TAB_HEIGHT), x=tab_center_x, z=tab_center_z - TAB_HEIGHT / 2)
s3d.hole(tab, TAB_HOLE_DIAMETER, depth=TAB_LENGTH + 2, on=s3d.local(tab, z=TAB_HEIGHT / 2, ry=90))
s3d.fillet(tab, TAB_EDGE_FILLET, edges="side")
s3d.join(body, tab)