import sand3d as s3d

LENGTH = 63.45
WIDTH = 41.27
THICKNESS = 0.762
HOLE_D = 1.8
SLOT_LENGTH = 6.0
SLOT_WIDTH = 0.9
STRAIGHT = LENGTH - WIDTH / 2

plate = s3d.at(s3d.extrude("plate", s3d.rect(WIDTH, STRAIGHT), THICKNESS), y=STRAIGHT / 4)
round_end = s3d.at(s3d.cylinder("round end", WIDTH, THICKNESS), y=-STRAIGHT / 4)
plate = s3d.join(plate, round_end)
s3d.hole(plate, HOLE_D, on=[(-WIDTH * 0.30, LENGTH * 0.31), (WIDTH * 0.30, LENGTH * 0.31)])
slot_tool = s3d.extrude("slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 1)
plate = s3d.cut(plate, s3d.at(slot_tool, z=-0.5))