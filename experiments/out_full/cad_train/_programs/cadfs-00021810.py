import sand3d as s3d

CENTER_SPACING = 26.0
OUTER_RADIUS = 3.5
INNER_RADIUS = 2.5
BAR_HALF_WIDTH = 2.0
THICKNESS = 5.0
BOOLEAN_CLEARANCE = 0.1

body = s3d.extrude("LinkBody", s3d.rect(CENTER_SPACING, 2.0 * BAR_HALF_WIDTH), THICKNESS)
body = s3d.join(body, s3d.at(s3d.cylinder("LeftOuter", 2.0 * OUTER_RADIUS, THICKNESS), x=-CENTER_SPACING / 2.0))
body = s3d.join(body, s3d.at(s3d.cylinder("RightOuter", 2.0 * OUTER_RADIUS, THICKNESS), x=CENTER_SPACING / 2.0))
s3d.hole(body, 2.0 * INNER_RADIUS, on=[(-CENTER_SPACING / 2.0, 0), (CENTER_SPACING / 2.0, 0)])