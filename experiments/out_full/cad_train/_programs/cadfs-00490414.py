import sand3d as s3d

MAJOR_RADIUS = 131.16
MINOR_RADIUS = 63.5
EXTRUSION_DEPTH = 381.0
DRAFT_ANGLE = 15.0

body = s3d.extrude("DraftedEllipse", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH, taper=-DRAFT_ANGLE)