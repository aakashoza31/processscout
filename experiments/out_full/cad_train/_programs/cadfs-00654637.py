import sand3d as s3d

RADIUS = 63.5
THICKNESS = 12.7
SEGMENTS = 128

plate = s3d.cylinder("Plate", 2 * RADIUS, THICKNESS)
s3d.at(plate, z=25.4)