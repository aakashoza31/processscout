import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
SLOT_WIDTH = 40.0
SLOT_HEIGHT = 20.0
RIB_SECTION_WIDTH = 6.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
CENTRAL_RIB_WIDTH = 8.0
CENTRAL_RIB_HEIGHT = 4.0
EDGE_CHAMFER = 0.5

base = s3d.extrude("Base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=PLATE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_HEIGHT - 2 * HOLE_OFFSET))

def rib(width, depth, x, y):
    return s3d.at(s3d.box("Rib", width, depth, RIB_HEIGHT), x=x, y=y, z=PLATE_THICKNESS)

front_y = -(PLATE_HEIGHT / 2 - CHAMFER_SIZE - RIB_SECTION_WIDTH / 2)
back_y = PLATE_HEIGHT / 2 - CHAMFER_SIZE - RIB_SECTION_WIDTH / 2
left_x = -(PLATE_WIDTH / 2 - CHAMFER_SIZE - RIB_SECTION_WIDTH / 2)
right_x = PLATE_WIDTH / 2 - CHAMFER_SIZE - RIB_SECTION_WIDTH / 2
front_length = PLATE_WIDTH - 2 * CHAMFER_SIZE
side_length = PLATE_HEIGHT - 2 * CHAMFER_SIZE
ribs = [rib(front_length, RIB_SECTION_WIDTH, 0, front_y), rib(front_length, RIB_SECTION_WIDTH, 0, back_y), rib(RIB_SECTION_WIDTH, side_length, left_x, 0), rib(RIB_SECTION_WIDTH, side_length, right_x, 0)]
central = s3d.at(s3d.box("Central rib", CENTRAL_RIB_WIDTH, PLATE_WIDTH, CENTRAL_RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(central, EDGE_CHAMFER, edges="top")
s3d.join(base, ribs, central)