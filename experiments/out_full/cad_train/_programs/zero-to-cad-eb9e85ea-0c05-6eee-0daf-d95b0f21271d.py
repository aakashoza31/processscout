import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_SPACING = 14.0
BASE_FILLET = 1.0
RIB_FILLET = 0.8

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, BASE_FILLET, edges="all")
ribs = [s3d.at(s3d.box("Rib", BASE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=offset, z=BASE_THICKNESS) for offset in [-RIB_SPACING, 0, RIB_SPACING]]
for rib in ribs:
    s3d.fillet(rib, RIB_FILLET, edges="all")
s3d.join(base, ribs)