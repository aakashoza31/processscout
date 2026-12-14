import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 50
BASE_HEIGHT = 10
RIB_LEFT_X = -5
RIB_RIGHT_X = 5
RIB_FRONT_Y = -25
RIB_BACK_Y = -5
RIB_HEIGHT = 3

base = s3d.at(s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT), z=RIB_HEIGHT / 2)
rib_profile = s3d.poly([(RIB_LEFT_X, RIB_FRONT_Y), (RIB_RIGHT_X, RIB_FRONT_Y), (RIB_RIGHT_X, RIB_BACK_Y)])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT)
s3d.join(base, rib)