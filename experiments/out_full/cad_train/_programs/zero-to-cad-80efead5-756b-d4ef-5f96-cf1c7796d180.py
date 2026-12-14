import sand3d as s3d

CLIP_WIDTH = 70.0
CLIP_HEIGHT = 20.0
CLIP_THICKNESS = 8.0
BARB_COUNT = 5
BARB_DEPTH = 3.0
BARB_BASE = 12.0
BARB_HEIGHT = 4.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 6.0
SLOT_OFFSET = 30.0
HOLE_DIAMETER = 2.0
HOLE_SPACING = 20.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("Clip", s3d.rect(CLIP_WIDTH, CLIP_HEIGHT, r=FILLET_RADIUS), CLIP_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=CLIP_THICKNESS, on=plate.face("top").move(x=SLOT_OFFSET - CLIP_WIDTH / 2, z=CLIP_THICKNESS / 2))
plate = s3d.at(plate, z=CLIP_THICKNESS / 2)
boss = s3d.at(s3d.box("Bottom extrusion", CLIP_WIDTH / 4, 2.0, CLIP_THICKNESS / 2), x=-CLIP_WIDTH / 4, z=0)
s3d.join(plate, boss)