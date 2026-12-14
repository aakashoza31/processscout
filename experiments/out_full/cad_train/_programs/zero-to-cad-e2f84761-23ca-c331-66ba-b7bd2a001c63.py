import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 4.0
RIB_ANGLE = 45.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 0.8

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.box("Rib", RIB_THICKNESS, PLATE_LENGTH, RIB_HEIGHT)
rib_frames = s3d.grid(1, 3, 0, RIB_SPACING, on=s3d.Frame().turn(rz=RIB_ANGLE))
ribs = s3d.at(rib, on=rib_frames)
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_SIZE)