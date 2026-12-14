import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 20.0
BASE_CHAMFER = 1.0
CAVITY_WIDTH = 40.0
CAVITY_DEPTH = 30.0
CAVITY_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 20.0
RIB_COUNT = 4
RIB_SPACING = 12.0
RIB_START = -30.0
RIB_CHAMFER = 0.5

body = s3d.box("Socket", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.chamfer(body, BASE_CHAMFER, edges="bottom")
s3d.pocket(body, s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH), depth=CAVITY_HEIGHT, on=body.face("bottom"))
frames = s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(y=RIB_START + (RIB_COUNT - 1) * RIB_SPACING / 2)
right_ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BASE_HEIGHT), x=BASE_WIDTH / 2 - RIB_THICKNESS / 2, on=frames)
left_ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BASE_HEIGHT), x=-(BASE_WIDTH / 2 - RIB_THICKNESS / 2), on=frames)
s3d.join(body, right_ribs, left_ribs)
s3d.transform(body, y=7.5)