import sand3d as s3d

OUTER_RADIUS = 82.5
INNER_RADIUS = 70
EXTRUSION_DEPTH = 178
OFFSET_DISTANCE = 25
SEGMENTS = 128

annulus = s3d.extrude("Annular extrusion", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(annulus, 2 * INNER_RADIUS)
