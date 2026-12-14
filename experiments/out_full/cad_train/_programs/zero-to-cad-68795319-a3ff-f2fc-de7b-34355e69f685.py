import sand3d as s3d

EXTRUDE_LENGTH = 20

profile = s3d.poly([(-1.5, -7.5), (-1.5, 2.5), (-0.5, 2.5), (1.5, 7.5), (1.5, 2.5), (-0.5, -7.5)])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_LENGTH)