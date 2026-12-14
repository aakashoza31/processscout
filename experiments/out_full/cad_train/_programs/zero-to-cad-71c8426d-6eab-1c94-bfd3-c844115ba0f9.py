import sand3d as s3d

ARM_LENGTH = 35.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
CENTRAL_HUB_WIDTH = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
PILOT_HOLE_DIA = 5.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 4.0
HOLE_OFFSET = 10.0
CHAMFER = 1.0

outer_reach = CENTRAL_HUB_WIDTH / 2 + ARM_LENGTH
overall_width = CENTRAL_HUB_WIDTH + 2 * ARM_LENGTH
half_hub = CENTRAL_HUB_WIDTH / 2
half_arm = ARM_WIDTH / 2
outline = [(-half_arm, outer_reach), (half_arm, outer_reach), (half_arm, half_hub), (outer_reach, half_hub), (outer_reach, -half_hub), (half_arm, -half_hub), (half_arm, -outer_reach), (-half_arm, -outer_reach), (-half_arm, -half_hub), (-outer_reach, -half_hub), (-outer_reach, half_hub), (-half_arm, half_hub)]
body = s3d.extrude("cross_body", s3d.poly(outline), ARM_THICKNESS)
rib_x = s3d.at(s3d.box("rib_x", overall_width, RIB_WIDTH, RIB_HEIGHT), z=ARM_THICKNESS)
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, overall_width, RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(body, rib_x, rib_y)
s3d.hole(body, PILOT_HOLE_DIA, on=s3d.ring(4, outer_reach - HOLE_OFFSET), cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.chamfer(body, CHAMFER, edges="side")