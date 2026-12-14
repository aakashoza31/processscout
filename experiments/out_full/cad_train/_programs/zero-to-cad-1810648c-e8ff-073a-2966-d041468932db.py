import sand3d as s3d

LENGTH = 80
SECTION_HEIGHT = 50
FLANGE_WIDTH = 30
FLANGE_THICKNESS = 6
WEB_THICKNESS = 4
WALL_THICKNESS = 2
CHAMFER_SIZE = 2
HOLE_DIAMETER = 6
HOLE_SPACING = 20
NUM_HOLES = 3

web_height = SECTION_HEIGHT - 2 * FLANGE_THICKNESS
web = s3d.at(s3d.box("web", WEB_THICKNESS, LENGTH, web_height), z=FLANGE_THICKNESS)
beam = s3d.at(s3d.box("top flange", FLANGE_WIDTH, LENGTH, FLANGE_THICKNESS), z=SECTION_HEIGHT - FLANGE_THICKNESS)
bottom = s3d.box("bottom flange", FLANGE_WIDTH, LENGTH, FLANGE_THICKNESS)
s3d.join(beam, web, bottom)
positions = s3d.grid(2, 1, HOLE_SPACING).move(x=-20)
s3d.hole(beam, HOLE_DIAMETER, depth=FLANGE_THICKNESS, on=positions)
s3d.hole(beam, HOLE_DIAMETER, depth=FLANGE_THICKNESS, on=s3d.grid(2, 1, HOLE_SPACING).move(x=-20).move(z=SECTION_HEIGHT))