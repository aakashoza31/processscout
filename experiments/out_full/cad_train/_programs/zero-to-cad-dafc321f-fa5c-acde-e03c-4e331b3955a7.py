import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 5
EDGE_FILLET_RADIUS = 6
CHAMFER_SIZE = 0.5
CROSS_SLOT_LENGTH = PLATE_DEPTH * 0.6
CROSS_SLOT_WIDTH = 6
HOLE_DIAMETER = 3.5
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 30
HOLES_X = 4
HOLES_Y = 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
slot = s3d.extrude("Cross slot", s3d.slot(CROSS_SLOT_LENGTH, CROSS_SLOT_WIDTH), PLATE_THICKNESS)
slots = s3d.at(slot, z=PLATE_THICKNESS / 2)
slots = s3d.at(slots, on=[s3d.Frame(), s3d.Frame().turn(rz=90)])
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)