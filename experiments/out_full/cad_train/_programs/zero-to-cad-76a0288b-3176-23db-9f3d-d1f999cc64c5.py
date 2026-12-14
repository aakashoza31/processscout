import sand3d as s3d

LENGTH = 80.0
WIDTH = 20.0
THICKNESS = 10.0
TAPER_LEN = 30.0

part = s3d.extrude("tapered_prism", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (-LENGTH / 2, WIDTH / 2), (LENGTH / 2 - TAPER_LEN, WIDTH / 2), (LENGTH / 2, 0), (LENGTH / 2 - TAPER_LEN, -WIDTH / 2)]), THICKNESS)