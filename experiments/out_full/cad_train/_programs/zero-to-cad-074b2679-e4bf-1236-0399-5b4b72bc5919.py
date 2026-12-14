import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_AMPLITUDE = 10.0
RIB_PERIODS = 2
HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.2
NUM_POINTS = 101

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
upper = s3d.spline([(-40, 3), (-30, 13), (-20, 3), (-10, -7), (0, 3), (10, 13), (20, 3), (30, -7), (40, 3)])
lower = s3d.spline([(40, -3), (30, -13), (20, -3), (10, 7), (0, -3), (-10, -13), (-20, -3), (-30, 7), (-40, -3)])
rib_profile = s3d.poly([upper, lower])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
plate = s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER_SIZE)
