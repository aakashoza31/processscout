import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
BODY_HEIGHT = 60
FLANGE_WIDTH = 12
FLANGE_HEIGHT = 8
INLET_DIAMETER = 20
OUTLET_DIAMETER = 30
FILLET_RADIUS = 2
VENT_HOLE_DIAMETER = 5
VENT_ROWS = 5
VENT_COLS = 8
VENT_SPACING = 8
BOLT_HOLE_DIAMETER = 4
BOLT_HOLE_SPACING = 30

outer_r = OUTER_DIAMETER / 2
inner_r = outer_r - WALL_THICKNESS
flange_r = outer_r + FLANGE_WIDTH
flange_bottom = BODY_HEIGHT - FLANGE_HEIGHT
cutter_extra = FLANGE_WIDTH + 2
cutter_depth = BODY_HEIGHT + cutter_extra

body = s3d.cylinder("valve_body", OUTER_DIAMETER, BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", 2 * flange_r, FLANGE_HEIGHT), z=flange_bottom)
s3d.join(body, flange)
s3d.hole(body, 2 * inner_r, depth=cutter_depth, on=s3d.Frame((0, 0, BODY_HEIGHT)))
s3d.fillet(body, FILLET_RADIUS, edges=["top", "bottom", "flange.top", "flange.bottom", "hole.rim"])

side_cutter_depth = OUTER_DIAMETER + FLANGE_WIDTH + cutter_extra
inlet_z = BODY_HEIGHT / 3
outlet_z = 2 * BODY_HEIGHT / 3
inlet_tool = s3d.at(s3d.cylinder("inlet_cutter", INLET_DIAMETER, side_cutter_depth), x=-cutter_extra / 2, z=inlet_z, ry=90)
s3d.cut(body, inlet_tool)
outlet_tool = s3d.at(s3d.cylinder("outlet_cutter", OUTLET_DIAMETER, side_cutter_depth), x=-cutter_extra / 2, z=outlet_z, ry=90)
s3d.cut(body, outlet_tool)

vent_depth = OUTER_DIAMETER + cutter_extra
vent_tool = s3d.at(s3d.cylinder("vent_cutter", VENT_HOLE_DIAMETER, vent_depth), y=vent_depth / 2 - cutter_extra, rx=90)
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING).move(z=BODY_HEIGHT / 2 - VENT_SPACING * (VENT_ROWS - 1) / 2)
s3d.cut(body, s3d.at(vent_tool, on=vent_frames))