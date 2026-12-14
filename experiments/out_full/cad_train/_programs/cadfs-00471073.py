import sand3d as s3d

OUTER_RADIUS = 60
HOLE_RADIUS = 1.7
THICKNESS = 3.2
SEGMENTS = 256

disk = s3d.extrude("Annular disk", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(disk, HOLE_RADIUS * 2)