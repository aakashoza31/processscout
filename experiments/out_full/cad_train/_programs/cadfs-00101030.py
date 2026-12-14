import sand3d as s3d
OUTER_RADIUS = 90
INNER_RADIUS = 40
EXTRUSION_DEPTH = 2500
SEGMENT_COUNT = 96

tube = s3d.extrude("Tube", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(tube, 2 * INNER_RADIUS)
