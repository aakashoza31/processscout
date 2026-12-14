import sand3d as s3d

TUBE_INNER_WIDTH = 2 * 150
TUBE_WALL = 160 - 150
TUBE_OUTER_WIDTH = TUBE_INNER_WIDTH + 2 * TUBE_WALL
TUBE_HEIGHT = 800
TUBE_OFFSET = 25
FLANGE_HALF_WIDTH = 200
FLANGE_WIDTH = 2 * FLANGE_HALF_WIDTH
FLANGE_THICKNESS = 10

base_shift = TUBE_OFFSET - FLANGE_THICKNESS / 2
tube = s3d.extrude("Square tube", s3d.rect(TUBE_OUTER_WIDTH, TUBE_OUTER_WIDTH), TUBE_HEIGHT)
s3d.at(tube, z=TUBE_OFFSET - base_shift)
opening = s3d.extrude("Tube opening cutter", s3d.rect(TUBE_INNER_WIDTH, TUBE_INNER_WIDTH), TUBE_HEIGHT + 2)
s3d.at(opening, z=TUBE_OFFSET - base_shift - 1)
s3d.cut(tube, opening)
flange = s3d.box("Flange", FLANGE_WIDTH, FLANGE_WIDTH, FLANGE_THICKNESS)
s3d.at(flange, z=0)
s3d.join(tube, flange)