import sand3d as s3d

HALF_WIDTH = 37
HALF_HEIGHT = 25
EXTRUSION_DEPTH = 15
FILLET_RADIUS = 7.5

part = s3d.extrude("RoundedExtrusion", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=FILLET_RADIUS), EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)