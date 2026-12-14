import sand3d as s3d

OUTER_WIDTH = 90.0
OUTER_LENGTH = 170.0
WALL_THICKNESS = 1.5
FLOOR_THICKNESS = 2.0
TRAY_HEIGHT = 20.0
TAB_LENGTH = 20.0
TAB_PROJECTION = 5.0
TAB_HEIGHT = 4.0
TAB_CENTER_Y = 35.68
TAB_CENTER_Z = 10.0

tray = s3d.extrude("tray", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), TRAY_HEIGHT)
tray = s3d.at(tray, x=-1.25)
tray = s3d.pocket(tray, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_LENGTH - 2 * WALL_THICKNESS), depth=TRAY_HEIGHT - FLOOR_THICKNESS, on=tray.face("top"))
tab = s3d.extrude("tab", s3d.rect(TAB_PROJECTION, TAB_LENGTH), TAB_HEIGHT)
tab = s3d.at(tab, x=46.25, y=TAB_CENTER_Y, z=TRAY_HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.join(tray, tab)
opening = s3d.box("tab hollow", TAB_PROJECTION - 2.0, TAB_LENGTH - 2.0, TAB_HEIGHT - 2.0)
opening = s3d.at(opening, x=46.25, y=TAB_CENTER_Y, z=TAB_CENTER_Z - (TAB_HEIGHT - 2.0) / 2)
s3d.cut(tray, opening)