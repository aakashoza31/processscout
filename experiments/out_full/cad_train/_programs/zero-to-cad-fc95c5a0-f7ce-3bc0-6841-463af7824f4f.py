import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 10.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 6.0
NOTCH_OFFSET = 20.0
FILLET_RADIUS = 2.0
CHAMFER = 1.0
SOCKET_RADIUS = 8.0
GROOVE_DEPTH = 1.0
GROOVE_WIDTH = 2.0

plate = s3d.extrude("BrassLatch", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, 0), (NOTCH_OFFSET - WIDTH / 2 + NOTCH_WIDTH, 0), (NOTCH_OFFSET - WIDTH / 2 + NOTCH_WIDTH, NOTCH_HEIGHT), (NOTCH_OFFSET - WIDTH / 2, NOTCH_HEIGHT), (NOTCH_OFFSET - WIDTH / 2, 0), (-WIDTH / 2, 0)]), THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, SOCKET_RADIUS * 2)
s3d.chamfer(plate, CHAMFER, edges="bottom", angle=80)
