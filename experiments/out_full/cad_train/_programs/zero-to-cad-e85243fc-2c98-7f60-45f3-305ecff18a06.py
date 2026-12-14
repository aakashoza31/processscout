import sand3d as s3d
import math
BASE_WIDTH = 80
BASE_HEIGHT = 60
LOFT_OFFSET = 8
LOFT_ANGLE = 10
TOP_WIDTH = 80
TOP_HEIGHT = 20
TAB_WIDTH = 6
TAB_HEIGHT = 30
TAB_EXTRUDE = 20
ANGLE = math.radians(LOFT_ANGLE)
Y_SHIFT = (LOFT_OFFSET + TAB_WIDTH / 2) / 2
first = s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), on=s3d.Frame((-10, Y_SHIFT, BASE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
second = s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), on=s3d.Frame((-10, Y_SHIFT - LOFT_OFFSET, BASE_HEIGHT / 2), normal=(0, -math.cos(ANGLE), math.sin(ANGLE)), up=(0, math.sin(ANGLE), math.cos(ANGLE))))
holder = s3d.loft("Holder", first, second)
tab = s3d.at(s3d.box("Tab", TAB_EXTRUDE, TAB_WIDTH, TAB_HEIGHT), x=40, y=Y_SHIFT, z=TAB_HEIGHT / 2)
s3d.join(holder, tab)