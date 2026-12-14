import sand3d as s3d
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 24.0
HEIGHT = 40.0
CHAMFER_DISTANCE = 2.0
WASHER_RECESS_DIAMETER = 14.0
WASHER_RECESS_DEPTH = 5.0
RECESS_OFFSET = 10.0
TAB_THICKNESS = 4.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
body = s3d.cylinder("XMountSocket", OUTER_DIAMETER, HEIGHT)
s3d.hole(body, INNER_DIAMETER, depth=HEIGHT)
flange = s3d.at(s3d.cylinder("flange", OUTER_DIAMETER + 6, 2.0), z=39.0)
s3d.join(body, flange)
rib = s3d.at(s3d.cylinder("rib", INNER_DIAMETER - 1.0, 10.0), z=28.0)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=OUTER_DIAMETER / 2 - TAB_THICKNESS - 0.5, y=TAB_WIDTH / 2, z=HEIGHT / 2)
s3d.join(body, tab)