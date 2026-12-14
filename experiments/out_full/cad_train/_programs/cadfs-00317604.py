import sand3d as s3d

ROD_RADIUS = 10
ROD_HALF_LENGTH = 200
ROD_LENGTH = 2 * ROD_HALF_LENGTH
SQUARE_HALF_WIDTH = 8
SQUARE_WIDTH = 2 * SQUARE_HALF_WIDTH
RECESS_DEPTH = 25

rod = s3d.at(s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH), z=0, anchor="bottom")
recess = s3d.at(s3d.box("SquareRecessCutter", SQUARE_WIDTH, SQUARE_WIDTH, RECESS_DEPTH), z=ROD_LENGTH - RECESS_DEPTH)
s3d.cut(rod, recess)