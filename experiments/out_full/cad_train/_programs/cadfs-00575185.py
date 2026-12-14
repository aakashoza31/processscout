import sand3d as s3d

HALF_WIDTH = 130.175
HALF_HEIGHT = 158.75
NOTCH_RADIUS = 12.7
EXTRUSION_DEPTH = 19.05
EXTRUSION_OFFSET = 25.4

plate = s3d.extrude("NotchedPlate", s3d.poly([
    (-HALF_WIDTH, 2 * HALF_HEIGHT),
    (-NOTCH_RADIUS, 2 * HALF_HEIGHT),
    s3d.arc(center=(0, 2 * HALF_HEIGHT), r=NOTCH_RADIUS, start=180, end=360),
    (NOTCH_RADIUS, 2 * HALF_HEIGHT),
    (HALF_WIDTH, 2 * HALF_HEIGHT),
    (HALF_WIDTH, 0),
    (-HALF_WIDTH, 0),
]), EXTRUSION_DEPTH)
s3d.at(plate, z=0, rx=90, y=EXTRUSION_OFFSET - EXTRUSION_DEPTH / 2)
s3d.transform(plate, z=-HALF_HEIGHT)