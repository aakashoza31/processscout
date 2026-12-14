import sand3d as s3d

HALF_WIDTH = 30
TOP_Y = 28.86
BOTTOM_Y = -31.14
EXTRUSION_DEPTH = 60

PYRAMID = s3d.extrude("DraftedExtrusion", s3d.rect(2 * HALF_WIDTH, TOP_Y - BOTTOM_Y), 30, taper=45)
s3d.at(PYRAMID, y=(TOP_Y + BOTTOM_Y) / 2)