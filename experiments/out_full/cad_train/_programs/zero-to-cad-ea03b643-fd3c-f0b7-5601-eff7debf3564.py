import sand3d as s3d

OUTER_DIA = 50.0
WALL_THICKNESS = 5.0
BODY_HEIGHT = 70.0
RIB_HEIGHT = 5.0
RIB_OUTWARD = 3.0
HOLE_DIA = 8.0
LIP_EXTRA_RADIUS = 4.0
LIP_HEIGHT = 4.0
CHAMFER_DISTANCE = 1.0

outer_radius = OUTER_DIA / 2
cavity_radius = outer_radius - WALL_THICKNESS
rib_bottom = BODY_HEIGHT / 2 - RIB_HEIGHT / 2
lip_radius = outer_radius + LIP_EXTRA_RADIUS

body = s3d.cylinder("body", OUTER_DIA, BODY_HEIGHT - CHAMFER_DISTANCE)
s3d.at(body, z=CHAMFER_DISTANCE)
base = s3d.cone("base chamfer", OUTER_DIA - 2 * CHAMFER_DISTANCE, CHAMFER_DISTANCE, d2=OUTER_DIA)
s3d.join(body, s3d.at(base, z=0))

rib = s3d.tube("rib", 2 * (outer_radius + RIB_OUTWARD), OUTER_DIA - 2 * CHAMFER_DISTANCE, RIB_HEIGHT)
s3d.at(rib, z=rib_bottom)
s3d.join(body, rib)

cavity = s3d.cylinder("cavity", 2 * cavity_radius, BODY_HEIGHT - WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)

lip = s3d.cylinder("top lip", 2 * lip_radius, LIP_HEIGHT)
s3d.at(lip, z=BODY_HEIGHT)
s3d.join(body, lip)

s3d.hole(body, HOLE_DIA, depth=WALL_THICKNESS + CHAMFER_DISTANCE, on=s3d.ring(3, cavity_radius - 2))