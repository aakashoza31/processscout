import sand3d as s3d

KNOB_WIDTH = 80.0
KNOB_HEIGHT = 30.0
KNOB_THICKNESS = 15.0
RECESS_WIDTH = 40.0
RECESS_DEPTH = 20.0
RECESS_HEIGHT = 5.0
BASE_CHAMFER = 1.0
KNURL_PITCH = 5.0
KNURL_HEIGHT = 3.0
KNURL_DEPTH = 1.0
LINE_WIDTH = 0.4

base = s3d.extrude("Knob", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, chamfer=BASE_CHAMFER), KNOB_THICKNESS)
s3d.chamfer(base, BASE_CHAMFER, edges="bottom")
s3d.pocket(base, s3d.rect(RECESS_WIDTH, RECESS_DEPTH), depth=RECESS_HEIGHT, on=base.face("top"))
xframes = s3d.grid(7, 4, KNURL_PITCH, KNURL_PITCH, on=s3d.Frame((KNOB_WIDTH / 2 - KNURL_DEPTH / 2, 0, KNOB_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
xframes2 = s3d.grid(7, 4, KNURL_PITCH, KNURL_PITCH, on=s3d.Frame((-KNOB_WIDTH / 2 + KNURL_DEPTH / 2, 0, KNOB_THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1)))
yframes = s3d.grid(7, 4, KNURL_PITCH, KNURL_PITCH, on=s3d.Frame((0, KNOB_HEIGHT / 2 - KNURL_DEPTH / 2, KNOB_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
yframes2 = s3d.grid(7, 4, KNURL_PITCH, KNURL_PITCH, on=s3d.Frame((0, -KNOB_HEIGHT / 2 + KNURL_DEPTH / 2, KNOB_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1)))
xcut1 = s3d.at(s3d.box("X grooves right", KNURL_HEIGHT + KNURL_DEPTH, KNURL_DEPTH, KNURL_DEPTH), on=xframes)
xcut2 = s3d.at(s3d.box("X grooves left", KNURL_HEIGHT + KNURL_DEPTH, KNURL_DEPTH, KNURL_DEPTH), on=xframes2)
ycut1 = s3d.at(s3d.box("Y grooves front", KNURL_DEPTH, KNURL_HEIGHT + KNURL_DEPTH, KNURL_DEPTH), on=yframes)
ycut2 = s3d.at(s3d.box("Y grooves back", KNURL_DEPTH, KNURL_HEIGHT + KNURL_DEPTH, KNURL_DEPTH), on=yframes2)
s3d.cut(base, xcut1, xcut2, ycut1, ycut2)