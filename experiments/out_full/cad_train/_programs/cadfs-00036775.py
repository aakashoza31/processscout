import sand3d as s3d

MAJOR_RADIUS = 114.3
MINOR_RADIUS = 25.4

ring = s3d.torus("RevolvedSolid", 2 * MAJOR_RADIUS, 2 * MINOR_RADIUS)
s3d.at(ring, rx=90, y=MINOR_RADIUS, z=MAJOR_RADIUS + MINOR_RADIUS)
