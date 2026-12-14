import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 20.0
RIB_OFFSET = 10.0
HOLE_RADIUS = 3.0
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 15.0
HOLES_X = 4
HOLES_Y = 3
CIRCLE_PATTERN_RADIUS = 25.0
CIRCLE_HOLE_COUNT = 12
CHAMFER_SIZE = 0.7
FILLET_RADIUS = 1.0

rib_x = PLATE_WIDTH / 2 - RIB_WIDTH / 2 - RIB_OFFSET
rib_depth = PLATE_DEPTH - 2 * RIB_OFFSET
plate = s3d.box("ParametricPlate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_depth, RIB_HEIGHT), x=rib_x, z=PLATE_THICKNESS)
s3d.chamfer(rib, CHAMFER_SIZE, angle=30)
s3d.join(plate, rib)
hole_frames = s3d.grid(HOLES_X, HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=rib_x)
circle_frames = s3d.ring(CIRCLE_HOLE_COUNT, CIRCLE_PATTERN_RADIUS).move(x=rib_x)
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frames + circle_frames)
