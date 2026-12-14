import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RIB_MARGIN = 10.0
RIB_WIDTH = 12.0
RIB_SPACING = 6.0
RIB_HEIGHT = 12.0
FILLET_RADIUS = 5.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
EMBED_DEPTH = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
top_offset = PLATE_THICKNESS - EMBED_DEPTH
rib_length = PLATE_LENGTH - 2 * RIB_MARGIN

def rib_at(y):
    rib = s3d.extrude("Rib", s3d.rect(rib_length, RIB_WIDTH), RIB_HEIGHT)
    s3d.fillet(rib, FILLET_RADIUS, edges="top")
    return s3d.at(rib, y=y, z=top_offset)

ribs = [rib_at(-RIB_WIDTH / 2 - RIB_SPACING / 2), rib_at(RIB_WIDTH / 2 + RIB_SPACING / 2)]
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))