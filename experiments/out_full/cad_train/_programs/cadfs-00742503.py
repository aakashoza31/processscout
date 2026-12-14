import sand3d as s3d

LENGTH = 100.0
HEIGHT = 60.0
DEPTH = 60.0
TOP_DROP = 15.0

solid = s3d.extrude("ParametricSolid", s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, HEIGHT - TOP_DROP), (-LENGTH / 2, HEIGHT)]), DEPTH)
solid = s3d.transform(solid, rx=90, z=HEIGHT / 2)
