import sand3d as s3d

LOBE_SPACING = 32
OUTER_RADIUS = 12.5
BORE_RADIUS = 9.5
BODY_DEPTH = 35
DEPTH_OFFSET = 25

web = s3d.at(s3d.extrude("Twin-lobe part", s3d.rect(OUTER_RADIUS, LOBE_SPACING), BODY_DEPTH), x=-OUTER_RADIUS / 2)
upper = s3d.at(s3d.cylinder("upper lobe", 2 * OUTER_RADIUS, BODY_DEPTH), y=LOBE_SPACING / 2)
lower = s3d.at(s3d.cylinder("lower lobe", 2 * OUTER_RADIUS, BODY_DEPTH), y=-LOBE_SPACING / 2)
s3d.join(web, upper, lower)
s3d.hole(web, 2 * BORE_RADIUS, on=[s3d.Frame((0, -LOBE_SPACING / 2, 0)), s3d.Frame((0, LOBE_SPACING / 2, 0))])