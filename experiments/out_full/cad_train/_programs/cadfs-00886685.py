import sand3d as s3d

PLATE_OFFSET = 25.4
PLATE_THICKNESS = 2.54
FEATURE_HEIGHT = 25.4
OUTER_RADIUS = 44.13
RING_INNER_RADIUS = 42.33
CENTER_RADIUS = 38.08
# Hex plate outline vertices, rounded to 0.01 mm from the sketch.
HEX_PLATE_OUTLINE = [(-55.48, 51.83), (17.14, 73.96), (72.63, 22.14), (55.48, -51.83), (-17.14, -73.96), (-72.63, -22.14)]

plate = s3d.extrude("HexPlate", s3d.poly(HEX_PLATE_OUTLINE), PLATE_THICKNESS)
ring = s3d.tube("OuterRing", 2 * OUTER_RADIUS, 2 * RING_INNER_RADIUS, FEATURE_HEIGHT)
disk = s3d.cylinder("CenterDisk", 2 * CENTER_RADIUS, FEATURE_HEIGHT)
s3d.join(plate, ring, disk)