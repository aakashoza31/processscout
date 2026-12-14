import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 50
BASE_THICKNESS = 8
RIB_WIDTH = 30
RIB_HEIGHT = 12
RIB_EXTRUSION = 5

plate = s3d.at(s3d.box("result", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS), y=BASE_THICKNESS / 2)
rib = s3d.extrude("rib", s3d.poly([(0, 0), (RIB_WIDTH, 0), (0, RIB_HEIGHT)]), RIB_EXTRUSION + BASE_THICKNESS / 1000)
rib = s3d.at(rib, y=-BASE_DEPTH / 2 + BASE_THICKNESS / 2 + BASE_THICKNESS / 1000, z=BASE_THICKNESS / 2, rx=90)
s3d.join(plate, rib)