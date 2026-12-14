import sand3d as s3d

BOTTOM_Z = -200.18
SHOULDER_Z = 74.82
TOP_Z = 89.82
PLATE_RIGHT = 14.0
PLATE_LEFT = 0.0
LIP_OUTER_X = -16.0
LIP_INNER_X = -15.95
LIP_CORNER_X = -15.746
RIB_INNER_X = -7.7
RIB_TIP_X = -5.74
RIB_JOIN_X = -5.1
RIB_TIP_Z = 75.94
LIP_LOWER_Z = 75.08
EXTRUSION_DEPTH = 300.0

profile = s3d.poly([
    (PLATE_LEFT + 1, 0),
    (PLATE_RIGHT + 1, 0),
    (PLATE_RIGHT + 1, TOP_Z - BOTTOM_Z),
    s3d.arc(through=(10.49 + 1, 91.06 - BOTTOM_Z), to=(6.81 + 1, 91.56 - BOTTOM_Z)),
    s3d.arc(through=(3.3 + 1, 91.1 - BOTTOM_Z), to=(PLATE_LEFT + 1, TOP_Z - BOTTOM_Z)),
    (PLATE_LEFT + 1, SHOULDER_Z - BOTTOM_Z),
    (RIB_JOIN_X + 1, SHOULDER_Z - BOTTOM_Z),
    (RIB_TIP_X + 1, RIB_TIP_Z - BOTTOM_Z),
    (RIB_INNER_X + 1, SHOULDER_Z - BOTTOM_Z),
    (LIP_CORNER_X + 1, SHOULDER_Z - BOTTOM_Z),
    s3d.arc(through=(-15.93 + 1, 74.9 - BOTTOM_Z), to=(LIP_OUTER_X + 1, LIP_LOWER_Z - BOTTOM_Z)),
    (LIP_OUTER_X + 1, 89.77 - BOTTOM_Z),
    s3d.arc(through=(-15.99 + 1, 89.81 - BOTTOM_Z), to=(LIP_INNER_X + 1, TOP_Z - BOTTOM_Z)),
    (PLATE_LEFT + 1, TOP_Z - BOTTOM_Z),
])
part = s3d.extrude("Extruded_Profile", profile, EXTRUSION_DEPTH,
                    on=s3d.Frame((-EXTRUSION_DEPTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))