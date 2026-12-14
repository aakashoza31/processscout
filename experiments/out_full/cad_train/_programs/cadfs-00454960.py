import sand3d as s3d

WIDTH = 12.7
DEPTH = 12.7
BASE_HEIGHT = 12.7
ROOF_HALF_SPAN = 11.72
ROOF_RISE = 15.01
BASE_Y_OFFSET = 0.298

part = s3d.box("part", WIDTH, DEPTH, BASE_HEIGHT)
part = s3d.at(part, y=BASE_Y_OFFSET)
profile = s3d.poly([(-ROOF_HALF_SPAN, 0), (ROOF_HALF_SPAN, 0), (0, ROOF_RISE)])
roof = s3d.extrude("roof", profile, WIDTH, both=True)
roof = s3d.at(roof, rx=90, rz=90, z=BASE_HEIGHT)
s3d.join(part, roof)