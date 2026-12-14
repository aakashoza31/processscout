import sand3d as s3d

AXIS_LENGTH = 6.06
MAJOR_RADIUS = 58.7121
TUBE_RADIUS = 1.7653

torus = s3d.at(s3d.torus("RevolvedCircle", 2 * MAJOR_RADIUS, 2 * TUBE_RADIUS), ry=90, z=MAJOR_RADIUS + TUBE_RADIUS)
