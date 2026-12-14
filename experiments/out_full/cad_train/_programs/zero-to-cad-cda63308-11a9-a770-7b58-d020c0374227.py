import sand3d as s3d

HALF_SQ = 30.0
OVERALL_HEIGHT = 80.0
CIRCLE_RADIUS = 35.0

bottom = s3d.at(s3d.rect(2 * HALF_SQ, 2 * HALF_SQ), z=0, rz=0)
top = s3d.at(s3d.circle(2 * CIRCLE_RADIUS), z=OVERALL_HEIGHT, rz=45)
loft = s3d.loft("Loft", bottom, top)