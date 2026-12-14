import sand3d as s3d
OUTER_HALF = 75
FRAME_HALF = 65
BAR_HALF = 5
DEPTH = 25

plate = s3d.box("GridFrame", 2 * OUTER_HALF, 2 * OUTER_HALF, DEPTH)
opening = s3d.box("opening tool", FRAME_HALF - BAR_HALF, FRAME_HALF - BAR_HALF, DEPTH + 2 * BAR_HALF)
openings = s3d.at(opening, on=s3d.grid(2, 2, FRAME_HALF + BAR_HALF, FRAME_HALF + BAR_HALF), z=-BAR_HALF)
s3d.cut(plate, openings)