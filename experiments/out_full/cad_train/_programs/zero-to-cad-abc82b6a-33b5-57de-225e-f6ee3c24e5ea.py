import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_DEPTH = 5.0
RIB_HEIGHT = 10.0
RIB_SPACING = 15.0
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 10.0
HOLE_OFFSET_Y = 5.0

profile = s3d.poly([(-ARM_WIDTH/2, -11.25), (ARM_WIDTH/2, -11.25), (ARM_WIDTH/2, ARM_HEIGHT-11.25), s3d.arc(center=(0, -2.5), r=18.75, start=36.87, end=143.13), (-ARM_WIDTH/2, -11.25)])
arm = s3d.extrude("Arm", profile, ARM_LENGTH)
cavity_profile = s3d.offset(profile, -WALL_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", cavity_profile, ARM_LENGTH-2*WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(arm, cavity)
rib = s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, ARM_LENGTH+4*RIB_SPACING)
rib = s3d.at(rib, x=RIB_DEPTH/2, y=-11.25)
s3d.join(arm, rib)
s3d.hole(arm, HOLE_DIAMETER, depth=WALL_THICKNESS*2, on=(HOLE_OFFSET_X, 11.25, ARM_LENGTH))