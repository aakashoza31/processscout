import sand3d as s3d

OUTER_RADIUS = 22.225
INNER_RADIUS = 19.05
THICKNESS = 1.5875

disk = s3d.extrude("Disk", s3d.circle(2 * OUTER_RADIUS), THICKNESS)