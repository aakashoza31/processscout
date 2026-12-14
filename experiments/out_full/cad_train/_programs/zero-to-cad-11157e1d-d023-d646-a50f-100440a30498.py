import sand3d as s3d
import math

PLATE_SIZE = 80
PLATE_THICKNESS = 5
PAD_DIAMETER = 30
PAD_HEIGHT = 4
HOLE_DIAMETER = 6
CSK_DIAMETER = 12
CSK_ANGLE = 82
HOLE_RADIUS = 35
HOLE_COUNT = 6
RIB_THICKNESS = 3
RIB_HEIGHT = 2
RIB_OFFSET = 10
CHAMFER_SIZE = 0.5

RIB_LENGTH = PLATE_SIZE - 2 * RIB_OFFSET

plate = s3d.box("plate", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, pad)
longitudinal_rib = s3d.at(s3d.box("longitudinal rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), z=-RIB_HEIGHT)
transverse_rib = s3d.at(s3d.box("transverse rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(plate, longitudinal_rib, transverse_rib)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
s3d.chamfer(plate, CHAMFER_SIZE, angle=20)