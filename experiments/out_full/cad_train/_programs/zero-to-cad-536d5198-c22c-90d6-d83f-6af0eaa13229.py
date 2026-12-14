import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
EDGE_MARGIN = RIB_SPACING
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
RIB_COUNT = int((PLATE_WIDTH - 2 * EDGE_MARGIN) / RIB_SPACING) + 1
base = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.soften(base, FILLET_RADIUS, angle=30)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
corner_x = PLATE_LENGTH / 2 - HOLE_OFFSET
corner_y = PLATE_WIDTH / 2 - HOLE_OFFSET
s3d.hole(base, HOLE_DIAMETER, on=[(corner_x, corner_y), (-corner_x, corner_y), (corner_x, -corner_y), (-corner_x, -corner_y)])