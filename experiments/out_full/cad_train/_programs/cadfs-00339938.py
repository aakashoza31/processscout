import sand3d as s3d
INNER_WIDTH = 3.2
INNER_HEIGHT = 5.0
BORDER_X = 2.5
BORDER_Y = 2.5
EXTRUSION_DEPTH = 17.6

frame = s3d.extrude("ExtrudedFrame", s3d.rect(INNER_WIDTH + 2 * BORDER_X, INNER_HEIGHT + 2 * BORDER_Y), EXTRUSION_DEPTH)
opening = s3d.extrude("OpeningTool", s3d.rect(INNER_WIDTH, INNER_HEIGHT), EXTRUSION_DEPTH)
s3d.cut(frame, opening)