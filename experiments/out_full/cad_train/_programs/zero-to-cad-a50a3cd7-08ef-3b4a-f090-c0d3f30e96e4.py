import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
SKIRT_HEIGHT = 12.0
SKIRT_THICKNESS = 4.0
HOLE_DIAMETER = 8.0
SKIRT_FILLET = 1.0
TOP_CHAMFER = 0.5

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=-PLATE_THICKNESS / 2)
skirt = s3d.extrude("skirt", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), SKIRT_HEIGHT)
inner = s3d.extrude("opening", s3d.rect(PLATE_LENGTH - 2 * SKIRT_THICKNESS, PLATE_WIDTH - 2 * SKIRT_THICKNESS), SKIRT_HEIGHT)
skirt = s3d.cut(skirt, inner)
skirt = s3d.at(skirt, z=0)
s3d.join(plate, skirt)
s3d.hole(plate, HOLE_DIAMETER, on=[(0, 0), (PLATE_LENGTH / 4, 0), (-PLATE_LENGTH / 4, 0)])
