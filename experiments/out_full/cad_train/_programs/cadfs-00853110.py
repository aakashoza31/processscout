import sand3d as s3d

BASE_WIDTH = 40
BASE_HEIGHT = 5
RIM_OUTER_WIDTH = 30
RIM_INNER_WIDTH = 20
RIM_HEIGHT = 10

base = s3d.box("Base", BASE_WIDTH, BASE_WIDTH, BASE_HEIGHT)
rim = s3d.at(s3d.box("Rim", RIM_OUTER_WIDTH, RIM_OUTER_WIDTH, RIM_HEIGHT), z=BASE_HEIGHT)
opening = s3d.at(s3d.box("Opening cutter", RIM_INNER_WIDTH, RIM_INNER_WIDTH, RIM_HEIGHT + 2), z=BASE_HEIGHT - 1)
s3d.cut(rim, opening)
s3d.join(base, rim)