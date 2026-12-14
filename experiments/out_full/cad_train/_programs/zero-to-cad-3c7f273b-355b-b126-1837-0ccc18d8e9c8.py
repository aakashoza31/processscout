import sand3d as s3d

BASE_WIDTH = 20
BASE_DEPTH = 20
BASE_HEIGHT = 5
TAB_WIDTH = 4
TAB_LENGTH = 10
TAB_DEPTH = 2

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_DEPTH), z=-TAB_DEPTH)
s3d.join(base, tab)
