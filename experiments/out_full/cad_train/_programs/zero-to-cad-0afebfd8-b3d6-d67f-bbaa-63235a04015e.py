import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 12.0
RIB_WIDTH = 8.0
RIB_START = INNER_DIAMETER / 2.0 - 0.2
body = s3d.extrude("body", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(body, INNER_DIAMETER)
body = s3d.at(body, z=RIB_WIDTH / 2.0)
rib_length = OUTER_DIAMETER / 2.0 - RIB_START
rib = s3d.box("rib", rib_length, THICKNESS, RIB_WIDTH)
rib = s3d.at(rib, x=RIB_START + rib_length / 2.0, y=-THICKNESS / 2.0)
s3d.join(body, rib)