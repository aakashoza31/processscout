import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 30.0
PLATE_THICKNESS = 6.0
RIB_THICKNESS = 4.0
RIB_MARGIN = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 10.0
HOLE_CLEARANCE = 5.5
HOLE_PITCH_X = 25.0
HOLE_PITCH_Y = 15.0
CHAMFER_SIZE = 1.0

RIB_HEIGHT = BRACKET_HEIGHT - 2 * RIB_MARGIN
NUM_RIBS = int((BRACKET_WIDTH - 2 * RIB_MARGIN) // RIB_SPACING) + 1

plate = s3d.at(s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT), PLATE_THICKNESS), z=RIB_DEPTH)
ribs = s3d.at(s3d.extrude("ribs", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_DEPTH), on=s3d.grid(NUM_RIBS, 1, RIB_SPACING), z=0)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_CLEARANCE, on=s3d.grid(3, 2, HOLE_PITCH_X, HOLE_PITCH_Y))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")