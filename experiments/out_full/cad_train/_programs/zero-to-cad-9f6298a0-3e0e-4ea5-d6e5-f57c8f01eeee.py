import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 3.0
CLIP_WIDTH = 30.0
CLIP_HEIGHT = 20.0
CLIP_WALL = 2.0
CLIP_TIP_RADIUS = 5.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 4.0
NUM_RIBS = 4
FLANGE_THICKNESS = 3.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.8

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=FILLET_RADIUS), BASE_HEIGHT)
outer = s3d.poly([(0, 0), (CLIP_WIDTH, 0), s3d.arc(center=(CLIP_WIDTH, CLIP_TIP_RADIUS), r=CLIP_TIP_RADIUS, start=-90, end=90), (CLIP_WIDTH, CLIP_HEIGHT), (0, CLIP_HEIGHT)])
inner = s3d.poly([(CLIP_WALL, CLIP_WALL), (CLIP_WIDTH-CLIP_WALL, CLIP_WALL), s3d.arc(center=(CLIP_WIDTH-CLIP_WALL, CLIP_WALL+CLIP_TIP_RADIUS), r=CLIP_TIP_RADIUS, start=-90, end=90), (CLIP_WIDTH-CLIP_WALL, CLIP_HEIGHT-CLIP_WALL), (CLIP_WALL, CLIP_HEIGHT-CLIP_WALL)])
clip = s3d.extrude("Clip", outer, CLIP_WALL, on=s3d.Frame((0, -32.25, BASE_HEIGHT)))
opening = s3d.extrude("Opening", inner, CLIP_WALL, on=s3d.Frame((0, -32.25, BASE_HEIGHT)))
s3d.cut(clip, opening)
s3d.join(base, clip)
flange = s3d.extrude("Flange", s3d.rect(BASE_WIDTH, FLANGE_THICKNESS), BASE_HEIGHT, on=s3d.Frame((0, 28.5, 0)))
s3d.join(base, flange)
ribs = [s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), BASE_HEIGHT + FLANGE_THICKNESS, on=s3d.Frame((x, 28.5, 0))) for x in (-36, -30, -24, -18)]
s3d.join(base, ribs)