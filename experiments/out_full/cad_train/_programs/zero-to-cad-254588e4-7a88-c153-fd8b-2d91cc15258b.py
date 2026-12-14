import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
RIB_WIDTH = 8
RIB_HEIGHT = 4
RIB_SPACING = 12
NUM_RIBS = 5
EDGE_FILLET_RADIUS = 3
CHAMFER_DISTANCE = 1
HOLE_DIAMETER = 5
HOLE_OFFSET = 10
CENTRAL_RIB_WIDTH = RIB_WIDTH * 1.5
CENTRAL_RIB_HEIGHT = RIB_HEIGHT * 1.5
TOTAL_SPAN = (NUM_RIBS - 1) * (RIB_WIDTH + RIB_SPACING)

def rounded_prism(name, width, length, height, x, y, z):
    part = s3d.extrude(name, s3d.rect(width, length, r=EDGE_FILLET_RADIUS), height)
    part = s3d.chamfer(part, CHAMFER_DISTANCE, angle=45)
    return s3d.at(part, x=x, y=y, z=z)

base = rounded_prism("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS, 0, 0, 0)
ribs = [rounded_prism("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT, (i - (NUM_RIBS - 1) / 2) * (RIB_WIDTH + RIB_SPACING), 0, PLATE_THICKNESS) for i in range(NUM_RIBS)]
central = rounded_prism("central_rib", CENTRAL_RIB_WIDTH, PLATE_LENGTH, CENTRAL_RIB_HEIGHT, 0, 0, PLATE_THICKNESS)
s3d.join(base, ribs, central)
s3d.hole(base, HOLE_DIAMETER, on=[(-PLATE_LENGTH / 2 + HOLE_OFFSET, -PLATE_WIDTH / 2 + HOLE_OFFSET), (PLATE_LENGTH / 2 - HOLE_OFFSET, -PLATE_WIDTH / 2 + HOLE_OFFSET), (-PLATE_LENGTH / 2 + HOLE_OFFSET, PLATE_WIDTH / 2 - HOLE_OFFSET), (PLATE_LENGTH / 2 - HOLE_OFFSET, PLATE_WIDTH / 2 - HOLE_OFFSET)])