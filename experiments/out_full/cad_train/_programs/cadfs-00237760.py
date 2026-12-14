import sand3d as s3d
BASE_WIDTH = 40
BASE_LENGTH = 65
BASE_THICKNESS = 2.5
RIB_WIDTH = 0.8
RIB_LENGTH = 50
RIB_HEIGHT = 0.8
RIB_COUNT = 5
RIB_SPACING = 5.8
FIRST_RIB_X = -8.7

part = s3d.box("Part", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
rib_frames = [s3d.Frame((FIRST_RIB_X + i * RIB_SPACING, 0, BASE_THICKNESS)) for i in range(RIB_COUNT)]
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=rib_frames)
s3d.join(part, ribs)