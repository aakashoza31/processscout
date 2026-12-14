import sand3d as s3d

FRAME_OUTER = 80
FRAME_HEIGHT = 10
WALL_THICKNESS = 5
RIB_WIDTH = 30
RIB_HEIGHT = 5
RIB_DEPTH = 5
CHAMFER_DIST = 1

base = s3d.extrude("base", s3d.rect(FRAME_OUTER, FRAME_OUTER, chamfer=CHAMFER_DIST), FRAME_HEIGHT)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_DIST), RIB_DEPTH), y=FRAME_OUTER / 2 - RIB_WIDTH / 2, z=FRAME_HEIGHT)
s3d.join(base, rib)