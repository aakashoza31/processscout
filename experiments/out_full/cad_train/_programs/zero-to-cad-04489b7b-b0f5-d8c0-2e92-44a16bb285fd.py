import sand3d as s3d

OUTER_DIA = 60
WALL_THICK = 5
CAP_HEIGHT = 30
TOP_THICK = 4
RIM_EXTENSION = 5
DOVETAIL_WIDTH = 25
DOVETAIL_DEPTH = 4
HOLE_DIA = 10
COUNTERBORE_DIA = 15
COUNTERBORE_DEPTH = 5

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICK
flange_radius = outer_radius + RIM_EXTENSION
cavity_height = CAP_HEIGHT - WALL_THICK
cutter_depth = WALL_THICK + 2
through_depth = CAP_HEIGHT + TOP_THICK

cap = s3d.cylinder("cap", OUTER_DIA, CAP_HEIGHT)
s3d.cut(cap, s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_height), z=WALL_THICK))
s3d.join(cap, s3d.at(s3d.cylinder("flange", flange_radius * 2, TOP_THICK), z=CAP_HEIGHT))
side_cut = s3d.at(s3d.box("side cut", DOVETAIL_DEPTH, cutter_depth, DOVETAIL_WIDTH), x=outer_radius - WALL_THICK / 2 - DOVETAIL_DEPTH / 2, y=-cutter_depth / 2, z=CAP_HEIGHT / 2 - DOVETAIL_WIDTH / 2)
s3d.cut(cap, side_cut)
s3d.hole(cap, HOLE_DIA, depth=through_depth, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=(0, 0))