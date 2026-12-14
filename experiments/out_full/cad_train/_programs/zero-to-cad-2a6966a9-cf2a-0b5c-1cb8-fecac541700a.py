import sand3d as s3d

ROD_LENGTH = 80.0
ROD_WIDTH = 12.0
ROD_HEIGHT = 12.0
TIP_FILLET = 2.0
TAB_LENGTH = 20.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 6.0
TAB_HOLE_DIAMETER = 3.0
TAB_HOLE_CBORE_DIAMETER = 5.0
TAB_HOLE_CBORE_DEPTH = 2.0
KNURL_START = 30.0
KNURL_END = 55.0
KNURL_PITCH = 4.0
KNURL_DEPTH = 1.5
CHAMFER_SIZE = 0.8

rod = s3d.at(s3d.box("rod", ROD_LENGTH, ROD_WIDTH, ROD_HEIGHT), x=10)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=-40)
body = s3d.join(rod, tab)
s3d.hole(body, TAB_HOLE_DIAMETER, on=s3d.Frame((-50, 0, 3), normal=(1, 0, 0)), cbore=(TAB_HOLE_CBORE_DIAMETER, TAB_HOLE_CBORE_DEPTH))
notches = s3d.at(s3d.box("notch", KNURL_DEPTH, KNURL_DEPTH, ROD_HEIGHT), on=s3d.grid(7, 1, KNURL_PITCH).move(x=-28, y=9.25, z=3))
s3d.cut(body, notches)
notches2 = s3d.at(s3d.box("notch", KNURL_DEPTH, KNURL_DEPTH, ROD_HEIGHT), on=s3d.grid(7, 1, KNURL_PITCH).move(x=-28, y=-9.25, z=3))
s3d.cut(body, notches2)