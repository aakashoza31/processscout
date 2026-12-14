import sand3d as s3d

LENGTH = 190
WIDTH = 90
RAIL = 5
CELL_WIDTH = 47.5
CELL_HEIGHT = 30
GRID_DEPTH = 5
CORNER_HEIGHT = 10
GRID_Z = 25
CORNER_BLOCK = 10

solid = s3d.at(s3d.box("Parametric grid frame", RAIL, WIDTH, GRID_DEPTH), x=-LENGTH / 2 + RAIL / 2)
right_rail = s3d.at(s3d.box("Outer rail right", RAIL, WIDTH, GRID_DEPTH), x=LENGTH / 2 - RAIL / 2)
bottom_rail = s3d.at(s3d.box("Outer rail bottom", LENGTH - 2 * RAIL, RAIL, GRID_DEPTH), y=-WIDTH / 2 + RAIL / 2)
top_rail = s3d.at(s3d.box("Outer rail top", LENGTH - 2 * RAIL, RAIL, GRID_DEPTH), y=WIDTH / 2 - RAIL / 2)
vertical_rails = s3d.at(s3d.box("Vertical rail", RAIL, WIDTH - 2 * RAIL, GRID_DEPTH), on=s3d.grid(3, 1, CELL_WIDTH))
horizontal_rails = s3d.at(s3d.box("Horizontal rail", LENGTH - 2 * RAIL, RAIL, GRID_DEPTH), on=s3d.grid(1, 2, 0, CELL_HEIGHT))
blocks = s3d.at(s3d.box("Corner block", CORNER_BLOCK, CORNER_BLOCK, CORNER_HEIGHT), on=s3d.grid(2, 2, LENGTH - CORNER_BLOCK, WIDTH - CORNER_BLOCK))
s3d.join(solid, right_rail, bottom_rail, top_rail, vertical_rails, horizontal_rails, blocks)