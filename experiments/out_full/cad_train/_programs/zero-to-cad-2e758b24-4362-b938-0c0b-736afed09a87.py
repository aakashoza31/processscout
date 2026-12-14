import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
BASE_THICKNESS = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
TAB_DEPTH = 15.0
TAB_EXTRA_HEIGHT = 10.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
CLEARANCE_GAP = 2.0
TOP_FILLET = 0.5

OVERALL_WIDTH = CLIP_WIDTH + 2 * TAB_DEPTH
RIB_LENGTH = CLIP_WIDTH - 2 * CLEARANCE_GAP
TAB_CENTER_Y = CLIP_WIDTH / 2 + TAB_DEPTH / 2

clip = s3d.box("Clip", CLIP_LENGTH, OVERALL_WIDTH, BASE_THICKNESS)
s3d.hole(clip, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])
rib = s3d.at(s3d.box("Central rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(clip, rib)
for side in (-1, 1):
    tab = s3d.at(s3d.box("Raised tab", CLIP_LENGTH, TAB_DEPTH, TAB_EXTRA_HEIGHT), y=side * TAB_CENTER_Y, z=BASE_THICKNESS)
    s3d.join(clip, tab)
s3d.chamfer(clip, CHAMFER_SIZE, edges="side")
s3d.fillet(clip, TOP_FILLET, edges="top")