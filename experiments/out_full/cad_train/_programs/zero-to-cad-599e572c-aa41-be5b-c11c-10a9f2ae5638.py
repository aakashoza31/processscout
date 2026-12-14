import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 0.8
TAB_WIDTH = 15.0
TAB_HEIGHT = 5.0
TAB_OFFSET = 30.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 4.0
RIDGE_WIDTH = 8.0
RIDGE_HEIGHT = 2.0
RIDGE_OFFSET = 5.0
HOLE_DIAMETER = 5.0

plate = s3d.extrude("connector_plate", s3d.poly([(-40.0, -30.0), (-10.0, -30.0), (-10.0, -25.0), (5.0, -25.0), (5.0, -30.0), (40.0, -30.0), (40.0, 30.0), (-40.0, 30.0)], chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), depth=SOCKET_HEIGHT, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER)