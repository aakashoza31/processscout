import sand3d as s3d

PART_WIDTH = 63.5
PART_DEPTH = 63.5
PART_HEIGHT = 50.8
CUT_DEPTH = 25.4
CUT1_WIDTH = 12.7
CUT1_DEPTH = 50.8
CUT2_WIDTH = 25.4
CUT2_DEPTH = 25.4

part = s3d.box("Part", PART_WIDTH, PART_DEPTH, PART_HEIGHT)
s3d.pocket(part, s3d.rect(CUT1_WIDTH, CUT1_DEPTH), CUT_DEPTH, on=part.face("top").move(x=-12.7, y=-6.35))
s3d.pocket(part, s3d.rect(CUT2_WIDTH, CUT2_DEPTH), CUT_DEPTH, on=part.face("top").move(x=19.05, y=6.35))