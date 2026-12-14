import sand3d as s3d

PATH_RADIUS = 69.85
RADIAL_WIDTH = 15.875
THICKNESS = 12.7
INNER_RADIUS = PATH_RADIUS - RADIAL_WIDTH

ring = s3d.extrude("Swept Ring", s3d.circle(2 * PATH_RADIUS), THICKNESS, both=True)
s3d.hole(ring, 2 * INNER_RADIUS)
s3d.transform(ring, rx=90, z=PATH_RADIUS)
