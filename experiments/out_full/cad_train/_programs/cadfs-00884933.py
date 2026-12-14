import sand3d as s3d

BASE_WIDTH = 115.8875
BASE_DEPTH = 104.775
BASE_THICKNESS = 25.4 + 1 / 101.6
TAB_WIDTH = 17.4625
TAB_DEPTH = 17.4625
TAB_HEIGHT = 1 / 203.2

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
tabs = s3d.at(s3d.box("RaisedTabs", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), on=s3d.grid(2, 2, 98.425, 87.3125), z=BASE_THICKNESS)
s3d.join(base, tabs)
