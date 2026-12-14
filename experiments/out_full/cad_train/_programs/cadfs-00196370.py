import sand3d as s3d

PLATE_LENGTH = 452.06
PLATE_WIDTH = 233.74
PLATE_DEPTH = 25

part = s3d.at(s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_DEPTH), x=0, y=0, z=0)
