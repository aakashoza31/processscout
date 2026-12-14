import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 70.0
PLATE_THICKNESS = 5.0
EDGE_RADIUS = 2.35
MAIN_HOLE_RADIUS = 2.25
CORNER_HOLE_RADIUS = 2.55
CORNER_HOLE_DEPTH = 3.5
ENGRAVING_DEPTH = 1.5
CHAMFER_WIDTH = 0.5

# Measured underside-bore centres, expressed relative to the centred plate; rounded to 0.01 mm.
CORNER_HOLES = [(-23.49, 27.41), (23.49, -27.41)]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=EDGE_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, MAIN_HOLE_RADIUS * 2)
s3d.hole(plate, CORNER_HOLE_RADIUS * 2, depth=CORNER_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
# Place the measured bores individually on the underside in their own frames.
s3d.hole(plate, CORNER_HOLE_RADIUS * 2, depth=CORNER_HOLE_DEPTH, on=s3d.Frame((-23.49, 27.41, 0), normal=(0, 0, -1)))
s3d.hole(plate, CORNER_HOLE_RADIUS * 2, depth=CORNER_HOLE_DEPTH, on=s3d.Frame((23.49, -27.41, 0), normal=(0, 0, -1)))
s3d.pocket(plate, s3d.text("MORA", 11), depth=ENGRAVING_DEPTH, on=plate.face("top").move(y=17))
s3d.pocket(plate, s3d.text("HMA", 11), depth=ENGRAVING_DEPTH, on=plate.face("top").move(y=-18))