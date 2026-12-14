import sand3d as s3d

LENGTH = 1000
WIDTH = 600
BASE_DEPTH = 895
LIP_WIDTH = 46.62
LIP_DEPTH = 55

solid = s3d.extrude("Solid", s3d.rect(LENGTH, WIDTH), BASE_DEPTH)
lip = s3d.at(s3d.extrude("lip", s3d.rect(LENGTH, LIP_WIDTH), LIP_DEPTH), y=WIDTH / 2 - LIP_WIDTH / 2, z=BASE_DEPTH)
s3d.join(solid, lip)