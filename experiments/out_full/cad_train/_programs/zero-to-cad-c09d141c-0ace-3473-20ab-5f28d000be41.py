import sand3d as s3d

TAB_WIDTH = 80.0
TAB_DEPTH = 40.0
TAB_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0
EDGE_CHAMFER = 1.5
RIB_CHAMFER = 0.5

RIB_PITCH = RIB_WIDTH + RIB_SPACING
RIB_COUNT = int(TAB_WIDTH // RIB_PITCH)
HOLE_OFFSET_X = TAB_WIDTH / 2 - 12.0
HOLE_OFFSET_Y = TAB_DEPTH / 2 - 12.0

def rib(x):
    part = s3d.box("Rib", RIB_WIDTH, TAB_DEPTH, RIB_HEIGHT)
    s3d.chamfer(part, RIB_CHAMFER, angle=45)
    return s3d.at(part, x=x, z=TAB_THICKNESS)

plate = s3d.box("Tab", TAB_WIDTH, TAB_DEPTH, TAB_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
RIBS = [rib((index - (RIB_COUNT - 1) / 2) * RIB_PITCH) for index in range(RIB_COUNT)]
s3d.join(plate, RIBS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))