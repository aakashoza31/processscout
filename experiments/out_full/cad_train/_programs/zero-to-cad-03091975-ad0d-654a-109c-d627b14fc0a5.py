import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 30.0
SEAM_GAP = 0.8
SEAM_OFFSET = 0.0
BRACKET_THICKNESS = 6.0
BRACKET_WIDTH = 30.0
BRACKET_HEIGHT = 20.0
BRACKET_HOLE_DIAMETER = 4.0
BRACKET_HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.8

base = s3d.at(s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), y=3)
rib = s3d.at(s3d.box("rib", BLOCK_LENGTH * 0.6, BLOCK_WIDTH * 0.3, BLOCK_HEIGHT * 0.2), y=3, z=BLOCK_HEIGHT)
s3d.join(base, rib)
s3d.cut(base, s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, BLOCK_HEIGHT + 2 * CHAMFER_SIZE), y=3, z=BLOCK_HEIGHT / 2))
s3d.cut(base, s3d.at(s3d.box("seam cutter", SEAM_GAP, BLOCK_LENGTH + 2 * CHAMFER_SIZE, BLOCK_HEIGHT + 2 * CHAMFER_SIZE), y=3, x=SEAM_OFFSET, z=BLOCK_HEIGHT / 2))
s3d.chamfer(base, CHAMFER_SIZE, edges="side")

bracket_x = -BLOCK_LENGTH / 2 + BRACKET_WIDTH / 2
bracket_y = -BLOCK_WIDTH / 2 - BRACKET_THICKNESS / 2 + 3
bracket = s3d.at(s3d.box("bracket", BRACKET_WIDTH, BRACKET_THICKNESS, BRACKET_HEIGHT), x=bracket_x, y=bracket_y)
s3d.hole(bracket, BRACKET_HOLE_DIAMETER, on=s3d.grid(2, 1, BRACKET_HOLE_SPACING).move(x=bracket_x, y=bracket_y))
s3d.chamfer(bracket, CHAMFER_SIZE, edges="side")
s3d.join(base, bracket)