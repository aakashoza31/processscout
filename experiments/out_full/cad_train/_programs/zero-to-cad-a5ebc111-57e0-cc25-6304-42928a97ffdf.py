import sand3d as s3d
OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 2.0
FILLET_RADIUS = 2.0
tray = s3d.extrude("tray", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=FILLET_RADIUS), OUTER_HEIGHT)
s3d.pocket(tray, s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, r=FILLET_RADIUS), depth=(OUTER_HEIGHT - WALL_THICKNESS) / 2, on=tray.face("top"))
rib = s3d.extrude("corner rib", s3d.poly([(0, 0), (RIB_THICKNESS, 0), (0, RIB_THICKNESS)]), OUTER_HEIGHT)
rib = s3d.at(rib, x=OUTER_LENGTH / 2 - WALL_THICKNESS, y=OUTER_WIDTH / 2 - WALL_THICKNESS, z=OUTER_HEIGHT / 2)
rib_x = s3d.transform(s3d.copy(rib), mirror="x")
rib_y = s3d.transform(s3d.copy(rib), mirror="y")
rib_xy = s3d.transform(s3d.copy(rib), mirror="x")
rib_xy = s3d.transform(rib_xy, mirror="y")
s3d.join(tray, rib, rib_x, rib_y, rib_xy)
