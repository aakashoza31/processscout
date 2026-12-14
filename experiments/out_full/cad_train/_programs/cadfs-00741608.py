import sand3d as s3d

HALF_WIDTH = 758.825
HALF_HEIGHT = 571.5
MEMBER_WIDTH = 19.05
EXTRUSION_DEPTH = 9.525
EXTRUSION_OFFSET = 25.4
COLUMN_PITCH = 374.65
ROW_PITCH = 374.65

frame = s3d.extrude("GridFrame", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), EXTRUSION_DEPTH)
openings = s3d.extrude("openings", s3d.rect(COLUMN_PITCH - MEMBER_WIDTH, ROW_PITCH - MEMBER_WIDTH), EXTRUSION_DEPTH + 2)
openings = s3d.at(openings, z=-1, on=s3d.grid(4, 3, px=COLUMN_PITCH, py=ROW_PITCH))
s3d.cut(frame, openings)