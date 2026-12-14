import sand3d as s3d

WIDTH = 76.2
HEIGHT = 50.8
WEB_WIDTH = 25.4
SLOT_BOTTOM = 12.7
SLOT_TOP = 38.1
OFFSET = 25.4
DEPTH = 152.4

profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, SLOT_TOP - HEIGHT / 2), (WEB_WIDTH - WIDTH / 2, SLOT_TOP - HEIGHT / 2), (WEB_WIDTH - WIDTH / 2, SLOT_BOTTOM - HEIGHT / 2), (WIDTH / 2, SLOT_BOTTOM - HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)