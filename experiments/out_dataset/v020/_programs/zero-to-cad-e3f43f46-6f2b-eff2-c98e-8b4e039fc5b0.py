import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
NOTCH_WIDTH = 40.0
NOTCH_HEIGHT = 20.0
NOTCH_OFFSET_X = (PLATE_LENGTH - NOTCH_WIDTH) / 2.0
TRI_BASE = 8.0
TRI_HEIGHT = 12.0
FIN_HEIGHT = 30.0
FIN_SPACING = 10.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
FIN_PITCH = TRI_BASE + FIN_SPACING
NUM_FINS = int((PLATE_LENGTH - FIN_SPACING) // FIN_PITCH)

plate = s3d.extrude("plate", s3d.poly([(0, 0), (NOTCH_OFFSET_X, 0), (NOTCH_OFFSET_X, NOTCH_HEIGHT), (NOTCH_OFFSET_X + NOTCH_WIDTH, NOTCH_HEIGHT), (NOTCH_OFFSET_X + NOTCH_WIDTH, 0), (PLATE_LENGTH, 0), (PLATE_LENGTH, PLATE_WIDTH), (0, PLATE_WIDTH)]), PLATE_THICKNESS)
plate = s3d.transform(plate, x=-PLATE_LENGTH / 2, y=-PLATE_WIDTH / 2)
s3d.hole(plate, HOLE_DIAMETER, on=[(-30, -20), (30, -20), (-30, 20), (30, 20)])
fin = s3d.extrude("fin", s3d.poly([(0, 0), (TRI_BASE, 0), (0, TRI_HEIGHT)]), FIN_HEIGHT)
fin = s3d.at(fin, z=PLATE_THICKNESS)
fins = s3d.at(fin, on=s3d.grid(NUM_FINS, 1, FIN_PITCH).move(x=-17, y=0))
s3d.join(plate, fins)
s3d.fillet(plate, FILLET_RADIUS, edges="side")