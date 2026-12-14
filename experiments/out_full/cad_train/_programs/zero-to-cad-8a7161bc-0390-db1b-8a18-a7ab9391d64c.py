import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CLIP_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 8.0
FILLET_RADIUS = 1.5
EDGE_CHAMFER = 0.5
KNURL_HEIGHT = 3.0
KNURL_WIDTH = 1.2
KNURL_SPACING = 3.0
KNURL_ROWS = 2
KNURL_DEPTH_OVERLAP = 0.8

prong_width = BASE_WIDTH - 2 * WALL_THICKNESS
prong = s3d.at(s3d.box("prong", prong_width, CLIP_LENGTH, WALL_THICKNESS), z=WALL_THICKNESS)
base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_HEIGHT, WALL_THICKNESS), y=BASE_HEIGHT / 2)
s3d.join(base, prong)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, WALL_THICKNESS + 0.01), z=WALL_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, EDGE_CHAMFER, angle=20)
rib_depth = WALL_THICKNESS + KNURL_DEPTH_OVERLAP
rib = s3d.box("knurl rib", KNURL_WIDTH, KNURL_HEIGHT, rib_depth)
rows = s3d.grid(13, 1, KNURL_SPACING).move(y=-0.5)
ribs_left = s3d.at(s3d.copy(rib), x=-(WALL_THICKNESS / 2 + KNURL_DEPTH_OVERLAP / 2))
ribs_left = s3d.at(ribs_left, on=rows)
ribs_right = s3d.at(s3d.copy(rib), x=(WALL_THICKNESS / 2 + KNURL_DEPTH_OVERLAP / 2))
ribs_right = s3d.at(ribs_right, on=rows)
s3d.delete(rib)
s3d.join(base, ribs_left, ribs_right)
