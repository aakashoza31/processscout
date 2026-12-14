import sand3d as s3d

WIDTH = 70.0
DEPTH = 50.0
THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER = 0.5
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
RIB_HEIGHT = 2.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 2.0
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 3.0
NOTCH_OFFSET = 10.0

plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER, edges="bottom")
notch = s3d.at(s3d.box("Side notch", NOTCH_WIDTH, THICKNESS, NOTCH_HEIGHT), x=-WIDTH / 2 + WIDTH / 2 - NOTCH_OFFSET - NOTCH_WIDTH / 2, y=DEPTH / 2 - THICKNESS / 2, z=THICKNESS / 2 - NOTCH_HEIGHT / 2)
s3d.cut(plate, notch)
slots = s3d.at(s3d.box("Rib slot", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), on=s3d.grid(5, 2, RIB_WIDTH + RIB_SPACING, RIB_SPACING * 2), z=THICKNESS - RIB_HEIGHT)
s3d.cut(plate, slots)
s3d.hole(plate, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))