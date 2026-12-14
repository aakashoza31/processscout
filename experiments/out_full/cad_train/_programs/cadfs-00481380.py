import sand3d as s3d

OUTER_RADIUS = 39.14
THICKNESS = 3.0
BORE_RADIUS = 15.05
LOBE_RADIUS = 2.3

# The five lobe-bore centres (x, y), in millimetres, are measured from the sketch.
LOBE_CENTERS = [(15.59, -2.27), (2.65, -15.52), (-13.94, -7.32), (-11.27, 11.00), (6.98, 14.12)]

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(part, BORE_RADIUS * 2)
s3d.hole(part, LOBE_RADIUS * 2, on=LOBE_CENTERS)