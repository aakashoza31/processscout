import sand3d as s3d

ROD_LENGTH = 70.0
ROD_RADIUS = 5.0
TAB_WIDTH = 4.0
TAB_HEIGHT = 8.0
SET_SCREW_POSITION = 30.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_HEAD_DIAMETER = 6.0
SET_SCREW_COUNTERSINK_ANGLE = 90
FILLET_RADIUS = 1.0
BOSS_RADIUS = 2.5
BOSS_LENGTH = 10.0

rod = s3d.cylinder("rod", 2 * ROD_RADIUS, ROD_LENGTH)
s3d.fillet(rod, FILLET_RADIUS, edges="top bottom")
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, ROD_LENGTH), x=ROD_RADIUS - TAB_WIDTH / 2)
s3d.join(rod, tab)
sink_depth = (SET_SCREW_HEAD_DIAMETER - SET_SCREW_DIAMETER) / 2
sink = s3d.at(s3d.cone("countersink", SET_SCREW_DIAMETER, sink_depth, d2=SET_SCREW_HEAD_DIAMETER), x=ROD_RADIUS + TAB_WIDTH / 2 - sink_depth, y=0, z=SET_SCREW_POSITION, ry=90)
s3d.join(rod, sink)
s3d.hole(rod, SET_SCREW_DIAMETER, on=s3d.Frame((ROD_RADIUS + TAB_WIDTH / 2, 0, SET_SCREW_POSITION), normal=(1, 0, 0), up=(0, 0, 1)))