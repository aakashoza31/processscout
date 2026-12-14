import sand3d as s3d
WIDTH = 80.0
DEPTH = 15.0
HEIGHT = 12.0
RIB_COUNT = 4
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
RIB_THICKNESS = 2.0
HOLE_CLEARANCE = 5.0
HOLE_OFFSET = 20.0
CHAMFER = 0.8
FILLET_RADIUS = 1.2
TAB_WIDTH = 20.0
TAB_HEIGHT = 8.0

body = s3d.at(s3d.box("Body", WIDTH, DEPTH, HEIGHT), x=-TAB_WIDTH / 2, z=RIB_HEIGHT)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, HEIGHT), x=WIDTH / 2, z=RIB_HEIGHT)
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), x=-TAB_WIDTH / 2)
s3d.join(body, tab, ribs)
s3d.chamfer(body, CHAMFER, edges="side")
s3d.fillet(body, FILLET_RADIUS, edges="top")