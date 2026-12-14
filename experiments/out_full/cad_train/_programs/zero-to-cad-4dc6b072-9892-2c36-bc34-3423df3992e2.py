import sand3d as s3d

GUSSET_SIZE = 30.0
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
THICKNESS = 8.0
PILOT_HOLE_DIA = 4.0
CHAMFER_DIST = 1.0

half_gusset = GUSSET_SIZE / 2
half_arm = ARM_WIDTH / 2
outline = s3d.poly([
    (-half_gusset - ARM_LENGTH, -half_arm),
    (-half_gusset, -half_arm),
    (-half_gusset, -half_gusset),
    (half_gusset, -half_gusset),
    (half_gusset, -half_arm),
    (half_gusset + ARM_LENGTH, -half_arm),
    (half_gusset + ARM_LENGTH, half_arm),
    (half_gusset, half_arm),
    (half_gusset, half_gusset),
    (-half_gusset, half_gusset),
    (-half_gusset, half_arm),
    (-half_gusset - ARM_LENGTH, half_arm),
], chamfer=CHAMFER_DIST)
part = s3d.extrude("Gusset", outline, THICKNESS)
s3d.hole(part, PILOT_HOLE_DIA, on=[(-half_gusset - ARM_LENGTH / 2, 0), (half_gusset + ARM_LENGTH / 2, 0)])