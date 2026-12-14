import sand3d as s3d
BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_HEIGHT = 8
RIB_WIDTH = 70
RIB_DEPTH = 6
RIB_HEIGHT = 4
base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rib = s3d.extrude("extrusion", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT)
rib = s3d.at(rib, on=base.face("bottom"), rz=180)
s3d.join(base, rib)