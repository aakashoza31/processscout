import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
FILLET_RADIUS = 4.0
RIB_START = 10.0
RIB_LENGTH = 60.0
RIB_BASE_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_TAPER_ANGLE = 30.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_ALONG = 30.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.chamfer(base, CHAMFER_DISTANCE)
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_BASE_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_START + RIB_LENGTH / 2 - ARM_LENGTH / 2, z=ARM_THICKNESS)
cutter = s3d.box("rib trim tool", RIB_LENGTH * 2, RIB_BASE_WIDTH * 2, RIB_HEIGHT)
cutter = s3d.at(cutter, x=RIB_START + RIB_LENGTH - ARM_LENGTH / 2, z=ARM_THICKNESS, ry=RIB_TAPER_ANGLE)
s3d.cut(rib, cutter)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=(HOLE_OFFSET_ALONG - ARM_LENGTH / 2, 0))