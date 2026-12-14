import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_OFFSET = 8.0
PAD_LENGTH = 30.0
PAD_WIDTH = 20.0
PAD_DEPTH = 2.0
PAD_CORNER_RADIUS = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 12.0

plate = s3d.box("Result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
pad = s3d.rect(PAD_LENGTH, PAD_WIDTH, r=PAD_CORNER_RADIUS)
s3d.pocket(plate, pad, depth=PAD_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, depth=PAD_DEPTH, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0), (0, 0)])
rib_center_offset = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_center_offset, z=PLATE_THICKNESS)
other_rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-rib_center_offset, z=PLATE_THICKNESS)
s3d.join(plate, ribs, other_rib)