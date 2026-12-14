import sand3d as s3d

OUTER_RADIUS = 49.81
EXTRUSION_DEPTH = 101.6
HOLE_RADIUS_1 = 19.85
HOLE_RADIUS_3 = 8.33

part = s3d.extrude("ExtrudedSketch", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS_1, on=[(-5.82, 28.37)])
s3d.hole(part, 2 * HOLE_RADIUS_3, on=[(-0.722, 11.6)])