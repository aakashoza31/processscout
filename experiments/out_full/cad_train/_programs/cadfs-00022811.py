import sand3d as s3d

OUTER_RADIUS = 31.75
HOLE_RADIUS = 1.25
THICKNESS = 0.794
SEGMENT_COUNT = 128

annular_extrusion = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS) - s3d.circle(2 * HOLE_RADIUS), THICKNESS)