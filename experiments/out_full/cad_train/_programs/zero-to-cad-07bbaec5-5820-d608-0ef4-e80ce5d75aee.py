import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
EDGE_OFFSET = 5.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
GROOVE_FILLET = 0.5
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 5.0
HOLE_GRID_X = 3
HOLE_GRID_Y = 2
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0

base = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=45)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_X, HOLE_GRID_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs_x = int((PLATE_LENGTH - 2 * EDGE_OFFSET) // RIB_SPACING)
ribs_y = int((PLATE_WIDTH - 2 * EDGE_OFFSET) // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(ribs_x, ribs_y, RIB_SPACING, RIB_SPACING).move(x=-PLATE_LENGTH / 2 + EDGE_OFFSET + RIB_SPACING / 2 + (ribs_x - 1) * RIB_SPACING / 2, y=-PLATE_WIDTH / 2 + EDGE_OFFSET + RIB_SPACING / 2 + (ribs_y - 1) * RIB_SPACING / 2), z=PLATE_THICKNESS)
s3d.join(base, ribs)
GX = PLATE_LENGTH / 2 - EDGE_OFFSET
GY = PLATE_WIDTH / 2 - EDGE_OFFSET
horizontal = s3d.at(s3d.box("horizontal groove", 2 * GX + GROOVE_WIDTH, GROOVE_WIDTH, GROOVE_DEPTH), y=GY, z=PLATE_THICKNESS-GROOVE_DEPTH)
horizontal2 = s3d.at(s3d.copy(horizontal), y=-GY)
vertical = s3d.at(s3d.box("vertical groove", GROOVE_WIDTH, 2 * GY + GROOVE_WIDTH, GROOVE_DEPTH), x=GX, z=PLATE_THICKNESS-GROOVE_DEPTH)
vertical2 = s3d.at(s3d.copy(vertical), x=-GX)
s3d.cut(base, horizontal, horizontal2, vertical, vertical2)