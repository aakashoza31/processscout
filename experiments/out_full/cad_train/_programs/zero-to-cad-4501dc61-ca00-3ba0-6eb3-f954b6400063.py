import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CAVITY_SIZE = 30.0
CAVITY_DEPTH = 3.5
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
HOLE_COUNT = 5
HOLE_SPACING = 12.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 15.0
RIB_THICKNESS = 2.0

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.pocket(plate, s3d.rect(CAVITY_SIZE, CAVITY_SIZE), depth=CAVITY_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=plate.face("top")))
rib_frames = s3d.grid(4, 1, RIB_SPACING).move(x=-PLATE_LENGTH / 2 + RIB_SPACING + 3 * RIB_SPACING / 2)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE)