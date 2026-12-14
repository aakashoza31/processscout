import sand3d as s3d

LEFT = -62.38
RIGHT = 252.22
BOTTOM = -42.1
TOP = 80.9
THICKNESS = 1.0
WIDTH = RIGHT - LEFT
HEIGHT = TOP - BOTTOM
GROOVE_DEPTH = 0.2
INSET = 5.0
GROOVE_WIDTH = 5.0

plate = s3d.box("Plaque", WIDTH, HEIGHT, THICKNESS)
lettering = s3d.extrude("Lettering cutter", s3d.text("131 A", min(WIDTH - 32.0, HEIGHT - 32.0)), THICKNESS + 1.0, on=s3d.Frame((0, 0, -0.5)))
s3d.cut(plate, lettering)

top_groove = s3d.box("Top groove cutter", WIDTH - 2 * INSET, GROOVE_WIDTH, GROOVE_DEPTH)
s3d.cut(plate, s3d.at(top_groove, y=HEIGHT / 2 - INSET - GROOVE_WIDTH / 2, z=THICKNESS - GROOVE_DEPTH))
bottom_groove = s3d.box("Bottom groove cutter", WIDTH - 2 * INSET, GROOVE_WIDTH, GROOVE_DEPTH)
s3d.cut(plate, s3d.at(bottom_groove, y=-HEIGHT / 2 + INSET + GROOVE_WIDTH / 2, z=THICKNESS - GROOVE_DEPTH))
side_groove = s3d.box("Side groove cutter", GROOVE_WIDTH, HEIGHT - 2 * INSET - 2 * GROOVE_WIDTH, GROOVE_DEPTH)
s3d.cut(plate, s3d.at(side_groove, x=-WIDTH / 2 + INSET + GROOVE_WIDTH / 2, z=THICKNESS - GROOVE_DEPTH))
side_groove = s3d.box("Side groove cutter", GROOVE_WIDTH, HEIGHT - 2 * INSET - 2 * GROOVE_WIDTH, GROOVE_DEPTH)
s3d.cut(plate, s3d.at(side_groove, x=WIDTH / 2 - INSET - GROOVE_WIDTH / 2, z=THICKNESS - GROOVE_DEPTH))