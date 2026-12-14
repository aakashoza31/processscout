import sand3d as s3d

INLET_RADIUS = 30.0
OUTLET_SIDE = 80.0
BODY_HEIGHT = 60.0
CHAMFER_DIST = 1.0

body = s3d.loft("LoftBody",
    s3d.circle(2 * INLET_RADIUS),
    s3d.at(s3d.rect(OUTLET_SIDE, OUTLET_SIDE), z=BODY_HEIGHT))