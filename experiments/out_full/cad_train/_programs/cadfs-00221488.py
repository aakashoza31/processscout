import sand3d as s3d

PLATE_WIDTH = 103
PLATE_HEIGHT = 97
THICKNESS = 5
EDGE_NOTCH_WIDTH = 5
EDGE_NOTCH_DEPTH = 5
TOP_LARGE_NOTCH_WIDTH = 15
TOP_LARGE_NOTCH_DEPTH = 8
HOLE_RADIUS = 1.6
INNER_SLOT_WIDTH = 5
INNER_SLOT_HEIGHT = 20

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
# Top and bottom edge notches
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_WIDTH, EDGE_NOTCH_DEPTH), depth=THICKNESS, on=s3d.Frame((-12.5, 46, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_WIDTH, EDGE_NOTCH_DEPTH), depth=THICKNESS, on=s3d.Frame((12.5, 46, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_WIDTH, EDGE_NOTCH_DEPTH), depth=THICKNESS, on=s3d.Frame((-12.5, -46, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_WIDTH, EDGE_NOTCH_DEPTH), depth=THICKNESS, on=s3d.Frame((12.5, -46, THICKNESS)))
# Left and right edge notches; their rectangles are turned to run vertically.
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_DEPTH, EDGE_NOTCH_WIDTH), depth=THICKNESS, on=s3d.Frame((-49, -12.5, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_DEPTH, EDGE_NOTCH_WIDTH), depth=THICKNESS, on=s3d.Frame((-49, 12.5, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_DEPTH, EDGE_NOTCH_WIDTH), depth=THICKNESS, on=s3d.Frame((49, -12.5, THICKNESS)))
s3d.pocket(plate, s3d.rect(EDGE_NOTCH_DEPTH, EDGE_NOTCH_WIDTH), depth=THICKNESS, on=s3d.Frame((49, 12.5, THICKNESS)))
# Large top opening and internal slots
s3d.pocket(plate, s3d.rect(TOP_LARGE_NOTCH_WIDTH, TOP_LARGE_NOTCH_DEPTH), depth=THICKNESS, on=s3d.Frame((32.5, 44.5, THICKNESS)))
s3d.pocket(plate, s3d.rect(INNER_SLOT_WIDTH, INNER_SLOT_HEIGHT), depth=THICKNESS, on=s3d.Frame((-22.5, 0, THICKNESS)))
s3d.pocket(plate, s3d.rect(INNER_SLOT_WIDTH, INNER_SLOT_HEIGHT), depth=THICKNESS, on=s3d.Frame((22.5, 0, THICKNESS)))
s3d.hole(plate, 2 * HOLE_RADIUS, on=[s3d.Frame((0, -46, THICKNESS)), s3d.Frame((0, 46, THICKNESS)), s3d.Frame((-49, 0, THICKNESS)), s3d.Frame((49, 0, THICKNESS))])