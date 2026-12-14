import sand3d as s3d
import math

PLATE_LENGTH = 80
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
CENTRAL_HOLE_DIA = 20
CORNER_HOLE_DIA = 5
CORNER_OFFSET = 10
CHAMFER_SIZE = 0.5
RIB_RADIUS = 6
RIB_EXTRUDE = 2
RIB_SPACING = 20
MARGIN = RIB_RADIUS + 2

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, CORNER_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_OFFSET, PLATE_WIDTH - 2 * CORNER_OFFSET))
rib = s3d.extrude("rib", s3d.polygon(3, RIB_RADIUS), RIB_EXTRUDE)
ribs = s3d.at(rib, on=s3d.grid(4, 4, RIB_SPACING, RIB_SPACING * math.sqrt(3) / 2), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
