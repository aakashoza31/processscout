import sand3d as s3d

PLATE_THICKNESS = 1
PAD_HEIGHT = 1
PAD_WIDTH = 8
PAD_GAP = 2
OUTER_X_MIN = -20
OUTER_X_MAX = 30
OUTER_Y_MIN = -10
OUTER_Y_MAX = 10
STEM_X_MIN = 0
BASE_Z = 25

base = s3d.extrude("Part", s3d.poly([(-25, 10), (-25, -10), (-5, -10), (-5, 0), (25, 0), (25, 10)]), PLATE_THICKNESS)
pad = s3d.extrude("pad", s3d.rect(PAD_WIDTH, PAD_WIDTH), PAD_HEIGHT + 0.01)
wide_pads = s3d.at(s3d.copy(pad), on=s3d.grid(2, 2, PAD_WIDTH + PAD_GAP, PAD_WIDTH + PAD_GAP).move(x=-15, y=0), z=PLATE_THICKNESS - 0.005)
stem_pads = s3d.at(pad, on=s3d.grid(3, 1, PAD_WIDTH + PAD_GAP).move(x=10, y=5), z=PLATE_THICKNESS - 0.005)
s3d.join(base, wide_pads, stem_pads)
