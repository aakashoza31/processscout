import sand3d as s3d
OUTER_DIAMETER = 70.0
KNOB_HEIGHT = 30.0
RIB_COUNT = 12
RIB_WIDTH = 2.0
RIB_DEPTH = 1.5
CENTRAL_BORE_DIAMETER = 20.0
SHOULDER_CHAMFER = 1.0
MOUNT_TAB_WIDTH = 15.0
MOUNT_TAB_HEIGHT = 5.0
MOUNT_TAB_OFFSET = 10.0
body = s3d.cylinder("knob", OUTER_DIAMETER, KNOB_HEIGHT)
tab_center_x = OUTER_DIAMETER / 2 + MOUNT_TAB_WIDTH / 2 - MOUNT_TAB_OFFSET
tab = s3d.at(s3d.box("mount tab", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, KNOB_HEIGHT), x=tab_center_x)
s3d.join(body, tab)
shoulder = s3d.at(s3d.cylinder("shoulder", OUTER_DIAMETER - 10, 5), z=KNOB_HEIGHT - 5)
s3d.join(body, shoulder)
s3d.hole(body, CENTRAL_BORE_DIAMETER)
groove = s3d.at(s3d.box("groove", RIB_DEPTH, RIB_WIDTH, KNOB_HEIGHT + 2 * SHOULDER_CHAMFER), x=OUTER_DIAMETER / 2 - RIB_DEPTH / 2, z=KNOB_HEIGHT / 2)
s3d.cut(body, s3d.at(groove, on=s3d.ring(RIB_COUNT, 0)))