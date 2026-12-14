import sand3d as s3d

RIB_HEIGHT = 8
RIB_WIDTH = 6
RIB_THICKNESS = 4

rib = s3d.extrude("rib_profile", s3d.poly([(-2, -4), (5, -4), (5, 0), (2, 0), (2, 4), (-2, 4)]), RIB_HEIGHT)
