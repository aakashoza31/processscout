import sand3d as s3d

CLAMP_LENGTH = 80.0
OUTER_RADIUS = 20.0
INNER_RADIUS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 30.0
RIB_THICKNESS = 3.0
RAMP_LENGTH = 10.0

BODY_LENGTH = CLAMP_LENGTH - 2 * RAMP_LENGTH

body = s3d.cylinder("Clamp", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * INNER_RADIUS)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")
rib = s3d.cylinder("Rib", 2 * (OUTER_RADIUS + RIB_THICKNESS), RIB_WIDTH)
s3d.at(rib, z=(BODY_LENGTH - RIB_WIDTH) / 2)
s3d.join(body, rib)