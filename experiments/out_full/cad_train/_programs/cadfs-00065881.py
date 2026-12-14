import sand3d as s3d

MAJOR_RADIUS = 17.8054
TUBE_RADIUS = 1.3081

ring = s3d.torus("ring", 2 * MAJOR_RADIUS, 2 * TUBE_RADIUS)
s3d.at(ring, ry=90)