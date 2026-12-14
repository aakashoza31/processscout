import sand3d as s3d

FLANGE_RADIUS = 25.0
SHAFT_RADIUS = 20.0
BORE_RADIUS = 7.0
FLANGE_THICKNESS = 5.0
SHAFT_LENGTH = 110.0
FILLET_RADIUS = 0.2

TOTAL_LENGTH = SHAFT_LENGTH + 2 * FLANGE_THICKNESS
body = s3d.cylinder("shaft", SHAFT_RADIUS * 2, TOTAL_LENGTH)
near = s3d.at(s3d.cylinder("near flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=0)
far = s3d.at(s3d.cylinder("far flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=TOTAL_LENGTH-FLANGE_THICKNESS)
s3d.join(body, near, far)
s3d.hole(body, BORE_RADIUS * 2)
s3d.fillet(body, FILLET_RADIUS, edges="all")