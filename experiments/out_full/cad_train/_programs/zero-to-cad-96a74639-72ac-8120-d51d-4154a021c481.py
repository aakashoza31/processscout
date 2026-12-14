import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
HUB_RADIUS = 15.0
HUB_HEIGHT = 6.0
TAP_DIAMETER = 4.2
TAP_SPACING_X = 40.0
TAP_SPACING_Y = 30.0
CORNER_FILLET_RADIUS = 5.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(hub, CHAMFER_SIZE, edges="top")
s3d.join(plate, hub)
s3d.hole(plate, TAP_DIAMETER, on=s3d.grid(2, 2, TAP_SPACING_X, TAP_SPACING_Y), depth=None)
s3d.at(plate, z=0)