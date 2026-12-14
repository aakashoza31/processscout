import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 10.0
RADIUS = HEIGHT / 2.0
HOLE_DIAMETER = 12.0
HOLE_SPACING = 40.0
CHAMFER_DISTANCE = 2.0
FILLET_DISTANCE = 0.8
RIB_WIDTH = WIDTH * 0.6
RIB_HEIGHT = THICKNESS * 0.5
RIB_THICKNESS = 2.0
POCKET_WIDTH = WIDTH * 0.4
POCKET_HEIGHT = THICKNESS * 0.6
POCKET_DEPTH = 3.0

plate = s3d.box("plate", WIDTH, HEIGHT, THICKNESS)
# The half-round cut is centred on the right edge, leaving a semicircular notch.
s3d.hole(plate, RADIUS * 2, on=(WIDTH / 2, 0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING).move(x=-WIDTH / 4))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=89)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=THICKNESS)
s3d.join(plate, rib)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.fillet(plate, FILLET_DISTANCE, edges="top")