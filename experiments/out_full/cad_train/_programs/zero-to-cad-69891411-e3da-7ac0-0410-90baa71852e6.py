import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_FILLET_HEIGHT = 3.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.6

arm_half = ARM_LENGTH / 2
arm_reach = ARM_LENGTH
cross_half_width = ARM_WIDTH / 2
rib_inner_width = RIB_WIDTH - 2.0

cross_profile = s3d.poly([
    (-arm_reach, -cross_half_width),
    (-cross_half_width, -cross_half_width),
    (-cross_half_width, -arm_reach),
    (cross_half_width, -arm_reach),
    (cross_half_width, -cross_half_width),
    (arm_reach, -cross_half_width),
    (arm_reach, cross_half_width),
    (cross_half_width, cross_half_width),
    (cross_half_width, arm_reach),
    (-cross_half_width, arm_reach),
    (-cross_half_width, cross_half_width),
    (-arm_reach, cross_half_width),
], fillet=FILLET_RADIUS)
cross = s3d.extrude("CrossArm", cross_profile, ARM_THICKNESS)
s3d.chamfer(cross, CHAMFER_DISTANCE, angle=45)
rib = s3d.at(s3d.box("RaisedCenterRib", rib_inner_width, rib_inner_width, RIB_FILLET_HEIGHT), z=ARM_THICKNESS)
s3d.join(cross, rib)
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, arm_half))