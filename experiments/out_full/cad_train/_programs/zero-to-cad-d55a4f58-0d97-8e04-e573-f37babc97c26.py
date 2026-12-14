import sand3d as s3d
import math

OUTER_DIA = 80.0
CAP_THICKNESS = 15.0
BEARING_OUTER_DIA = 30.0
BEARING_INNER_DIA = 20.0
BEARING_POCKET_DEPTH = 10.0
SET_SCREW_DIA = 5.0
SET_SCREW_ANGLE_DEG = 45.0
SET_SCREW_OFFSET = 5.0
FILLET_RADIUS = 0.8
TAB_WIDTH = 12.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 8.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0

cap = s3d.cylinder("cap", OUTER_DIA, CAP_THICKNESS)
s3d.pocket(cap, s3d.circle(BEARING_OUTER_DIA), depth=BEARING_POCKET_DEPTH, on=cap.face("top"))
s3d.hole(cap, BEARING_INNER_DIA)
screw_radius = OUTER_DIA / 2 - TAB_THICKNESS - SET_SCREW_OFFSET
screw_frame = s3d.Frame((screw_radius / math.sqrt(2), screw_radius / math.sqrt(2), 0))
s3d.hole(cap, SET_SCREW_DIA, on=screw_frame)
s3d.soften(cap, FILLET_RADIUS)
tab = s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
s3d.join(cap, s3d.at(s3d.copy(tab), x=OUTER_DIA / 2 - TAB_THICKNESS / 2))
s3d.join(cap, s3d.at(s3d.copy(tab), x=-(OUTER_DIA / 2 - TAB_THICKNESS / 2)))
s3d.join(cap, s3d.at(s3d.copy(tab), y=OUTER_DIA / 2 - TAB_THICKNESS / 2))
s3d.join(cap, s3d.at(s3d.copy(tab), y=-(OUTER_DIA / 2 - TAB_THICKNESS / 2)))
s3d.delete(tab)
rib_spacing = OUTER_DIA / 2 - RIB_WIDTH / 2 - 5
rib = s3d.box("rib", RIB_WIDTH, CAP_THICKNESS, RIB_HEIGHT)
s3d.join(cap, s3d.at(s3d.copy(rib), x=-rib_spacing))
s3d.join(cap, s3d.at(s3d.copy(rib), x=rib_spacing))
s3d.delete(rib)