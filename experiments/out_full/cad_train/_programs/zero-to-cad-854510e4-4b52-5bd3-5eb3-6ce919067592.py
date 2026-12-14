import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
CAP_HEIGHT = 30.0
SNAP_TAB_WIDTH = 12.0
SNAP_TAB_HEIGHT = 10.0
SNAP_TAB_THICKNESS = 2.0
FLEX_NOTCH_DEPTH = 0.8
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_DEPTH = 15.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_height = CAP_HEIGHT - 2 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS
tab_origin_x = outer_radius - SNAP_TAB_THICKNESS / 2
hole_offset_y = outer_radius / 2

body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.cylinder("Interior cavity", 2 * inner_radius, inner_height)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
tab = s3d.box("Snap tab", SNAP_TAB_THICKNESS, SNAP_TAB_WIDTH, SNAP_TAB_HEIGHT)
tab = s3d.at(tab, x=tab_origin_x + SNAP_TAB_THICKNESS / 2, y=0, z=CAP_HEIGHT - SNAP_TAB_HEIGHT / 2)
s3d.join(body, tab)
notch = s3d.box("Flex notch cutter", FLEX_NOTCH_DEPTH + cutter_extra, FLEX_NOTCH_DEPTH, SNAP_TAB_HEIGHT / 2)
notch = s3d.at(notch, x=tab_origin_x + (FLEX_NOTCH_DEPTH - cutter_extra) / 2, y=-SNAP_TAB_THICKNESS / 2, z=CAP_HEIGHT - SNAP_TAB_HEIGHT / 4)
s3d.cut(body, notch)
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=CLEARANCE_HOLE_DEPTH + cutter_extra, on=body.face("top").move(y=hole_offset_y))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)