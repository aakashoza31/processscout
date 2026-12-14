import sand3d as s3d
OUTER_RADIUS = 3.55
INNER_RADIUS = 3.17
EXTRUSION_DEPTH = 914.4
TUBE = s3d.extrude("ParametricTube", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(TUBE, 2 * INNER_RADIUS)
