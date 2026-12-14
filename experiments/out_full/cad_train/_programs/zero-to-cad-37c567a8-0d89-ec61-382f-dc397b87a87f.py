import sand3d as s3d

TAB_WIDTH = 60.0
TAB_DEPTH = 30.0
TAB_THICKNESS = 4.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0
HOLE_DIAMETER = 4.2
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 2.0
OUTER_FILLET = 0.05

base = s3d.box("base", TAB_WIDTH, TAB_DEPTH, TAB_THICKNESS)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, TAB_THICKNESS), x=TAB_WIDTH / 2 - NOTCH_WIDTH / 2, z=TAB_THICKNESS / 2)
s3d.cut(base, notch)
rib_length = TAB_DEPTH - 2 * RIB_OFFSET
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-TAB_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2, z=RIB_HEIGHT / 2)
s3d.join(base, rib)
s3d.fillet(base, OUTER_FILLET, edges="top")
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))