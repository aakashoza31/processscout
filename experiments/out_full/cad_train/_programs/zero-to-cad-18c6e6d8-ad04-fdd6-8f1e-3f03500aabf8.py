import sand3d as s3d

BASE_WIDTH = 60
BASE_HEIGHT = 30
BASE_THICKNESS = 6
BASE_FILLET = 2
STEM_DIAMETER = 12
STEM_LENGTH = 30
EMBED_DEPTH = 1.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=BASE_FILLET), BASE_THICKNESS)
stem = s3d.cylinder("Stem", STEM_DIAMETER, STEM_LENGTH)
stem = s3d.at(stem, z=BASE_THICKNESS - EMBED_DEPTH)
s3d.chamfer(stem, CHAMFER_SIZE, edges="top")
s3d.join(base, stem)