import sand3d as s3d

HALF_WIDTH = 49
BOTTOM_Y = -75
SHOULDER_Y = 75
APEX_Y = 124
PLATE_DEPTH = 3
SLOT_OUTER_X = 43
SLOT_INNER_X = 40
SLOT_TOP_Y = 0
BOTTOM_LIP_Y = -78
LIP_INNER_X = 28

outline = s3d.poly([
    (-HALF_WIDTH, BOTTOM_Y),
    s3d.spline([(-HALF_WIDTH, BOTTOM_Y), (-51, -37.5), (-HALF_WIDTH, 0)]),
    s3d.spline([(-HALF_WIDTH, 0), (-47, 37.5), (-HALF_WIDTH, SHOULDER_Y)]),
    (0, APEX_Y),
    (HALF_WIDTH, SHOULDER_Y),
    s3d.spline([(HALF_WIDTH, SHOULDER_Y), (47, 37.5), (HALF_WIDTH, 0)]),
    s3d.spline([(HALF_WIDTH, 0), (51, -37.5), (HALF_WIDTH, BOTTOM_Y)]),
])
panel = s3d.at(s3d.extrude("panel", outline, PLATE_DEPTH), y=-24.5)
cutters = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_OUTER_X-SLOT_INNER_X, SLOT_TOP_Y-BOTTOM_Y), 2*PLATE_DEPTH, both=True), x=-(SLOT_OUTER_X+SLOT_INNER_X)/2, y=(BOTTOM_Y+SLOT_TOP_Y)/2-24.5)
right_cutter = s3d.transform(s3d.copy(cutters), mirror="x")
s3d.cut(panel, cutters, right_cutter)
lips = [
    s3d.at(s3d.box("lip", SLOT_INNER_X-LIP_INNER_X, BOTTOM_Y-BOTTOM_LIP_Y, PLATE_DEPTH), x=-(SLOT_INNER_X+LIP_INNER_X)/2, y=(BOTTOM_Y+BOTTOM_LIP_Y)/2-24.5),
    s3d.at(s3d.box("lip", SLOT_INNER_X-LIP_INNER_X, BOTTOM_Y-BOTTOM_LIP_Y, PLATE_DEPTH), x=(SLOT_INNER_X+LIP_INNER_X)/2, y=(BOTTOM_Y+BOTTOM_LIP_Y)/2-24.5),
    s3d.at(s3d.box("lip", HALF_WIDTH-SLOT_OUTER_X, BOTTOM_Y-BOTTOM_LIP_Y, PLATE_DEPTH), x=-(HALF_WIDTH+SLOT_OUTER_X)/2, y=(BOTTOM_Y+BOTTOM_LIP_Y)/2-24.5),
    s3d.at(s3d.box("lip", HALF_WIDTH-SLOT_OUTER_X, BOTTOM_Y-BOTTOM_LIP_Y, PLATE_DEPTH), x=(HALF_WIDTH+SLOT_OUTER_X)/2, y=(BOTTOM_Y+BOTTOM_LIP_Y)/2-24.5),
]
s3d.join(panel, lips)