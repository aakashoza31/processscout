import sand3d as s3d
OUTER_DIAMETER = 70.0
BORE_DIAMETER = 22.0
THICKNESS = 6.0
NOTCH_WIDTH = 12.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 8.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_PATTERN_COUNT = 4
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0
MOUNT_TAB_WIDTH = 20.0
MOUNT_TAB_HEIGHT = 10.0
MOUNT_TAB_OFFSET = 5.0

collar = s3d.extrude("collar", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(collar, BORE_DIAMETER)
notches = s3d.extrude("notch", s3d.rect(NOTCH_WIDTH, (OUTER_DIAMETER - BORE_DIAMETER) / 2), THICKNESS)
notches = s3d.at(notches, x=BORE_DIAMETER / 2 + (OUTER_DIAMETER - BORE_DIAMETER) / 4)
s3d.cut(collar, s3d.at(notches, on=s3d.ring(3, 0)))
s3d.hole(collar, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_PATTERN_RADIUS))
ribs = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), THICKNESS)
ribs = s3d.at(ribs, x=BORE_DIAMETER / 2 + RIB_OFFSET + RIB_WIDTH / 2)
s3d.join(collar, s3d.at(ribs, on=s3d.ring(4, 0)))
tab = s3d.box("mounting tab", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, THICKNESS)
tab = s3d.at(tab, x=OUTER_DIAMETER / 2 + MOUNT_TAB_OFFSET)
s3d.join(collar, tab)