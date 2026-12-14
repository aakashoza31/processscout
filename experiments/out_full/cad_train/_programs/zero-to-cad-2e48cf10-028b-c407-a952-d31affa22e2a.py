import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 20.0
FRAME_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 3.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 5.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=RIB_HEIGHT)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT), on=s3d.grid(2, 2, PLATE_LENGTH - RIB_WIDTH, PLATE_WIDTH - RIB_LENGTH))
s3d.join(plate, ribs)
outer_frame = s3d.at(s3d.cylinder("FrameOuter", FRAME_OUTER_RADIUS * 2, FRAME_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, outer_frame)
s3d.hole(plate, FRAME_INNER_RADIUS * 2, on=(0, 0))