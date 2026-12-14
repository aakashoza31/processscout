import sand3d as s3d

WIDTH = 80.0
LENGTH = 450.0
DEPTH = 20.0
BEVEL_LENGTH = 20.0

profile = s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2 - BEVEL_LENGTH, DEPTH), (-LENGTH / 2 + BEVEL_LENGTH, DEPTH)])
solid = s3d.extrude("ParametricSolid", profile, WIDTH)
s3d.at(solid, x=0, y=0, z=0, rx=90, rz=90)