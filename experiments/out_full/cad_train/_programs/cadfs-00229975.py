import sand3d as s3d

MAJOR_RADIUS = 241.3
TUBE_RADIUS = 3.175
AXIS_LENGTH = 32.12

ring = s3d.torus("RevolvedCircle", MAJOR_RADIUS * 2, TUBE_RADIUS * 2)
ring = s3d.transform(ring, rx=90)
ring = s3d.at(ring, z=MAJOR_RADIUS + TUBE_RADIUS)