import sand3d as s3d

LENGTH = 80
WIDTH = 50
THICKNESS = 10
SLOT_WIDTH = 7
SLOT_LENGTH = 20
EDGE_BREAK = 0.8

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS + 1, on=plate.face("top"))
s3d.chamfer(plate, EDGE_BREAK, edges="top")