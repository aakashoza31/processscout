import sand3d as s3d

OUTER_WIDTH = 2000
OUTER_HEIGHT = 1500
WALL_THICKNESS = 20
EXTRUSION_DEPTH = 100
EXTRUSION_OFFSET = 25

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), EXTRUSION_DEPTH)
opening = s3d.at(s3d.box("Opening", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, EXTRUSION_DEPTH + 2), z=-1)
s3d.cut(frame, opening)
