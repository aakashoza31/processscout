import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 15.0
THICKNESS = 8.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0
BEVEL_DISTANCE = 1.2
HOLE_DEPTH = THICKNESS + RIB_HEIGHT

base_x = s3d.box("cross base", ARM_LENGTH, ARM_WIDTH, THICKNESS)
base_y = s3d.at(s3d.box("cross arm", ARM_WIDTH, ARM_LENGTH, THICKNESS))
s3d.join(base_x, base_y)
rib = s3d.at(s3d.box("central rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base_x, rib)
s3d.hole(base_x, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, ARM_LENGTH / 2, start=0, angle=360).turn(rz=0))
s3d.chamfer(base_x, BEVEL_DISTANCE)