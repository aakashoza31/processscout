import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 10.0
HOLE_OFFSET = 15.0
NOTCH_RADIUS = 6.0
NOTCH_OFFSET = 20.0

plate = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("Rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
s3d.join(plate, rib)
hole_center_x = -PLATE_LENGTH / 2 + HOLE_OFFSET
hole_frames = s3d.grid(8, 1, HOLE_SPACING).move(x=hole_center_x)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
