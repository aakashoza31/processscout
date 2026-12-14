import sand3d as s3d

FLANGE_DIAMETER = 80
FLANGE_THICKNESS = 10
HUB_DIAMETER = 30
HUB_HEIGHT = 15
GROOVE_WIDTH = 5
GROOVE_DEPTH = 2
CHAMFER_ANGLE = 30
CHAMFER_DIST = 0.5
TAP_HOLE_DIAMETER = 5
TAP_HOLE_DEPTH = HUB_HEIGHT - 2
TAP_SPACING = 15
TAP_ROWS = 2
TAP_COLS = 3
RIB_THICKNESS = 2
RIB_OUTER_RADIUS = FLANGE_DIAMETER / 2 - 2
RIB_INNER_RADIUS = HUB_DIAMETER / 2 + 2
CUTTER_CLEARANCE = FLANGE_THICKNESS / 10
GROOVE_OUTER_RADIUS = FLANGE_DIAMETER / 2 + CUTTER_CLEARANCE

base = s3d.at(s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=2)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=FLANGE_THICKNESS + 2)
s3d.join(base, hub)
s3d.chamfer(base, CHAMFER_DIST, angle=CHAMFER_ANGLE)
groove_outer = s3d.cylinder("groove outer", 2 * GROOVE_OUTER_RADIUS, GROOVE_DEPTH + CUTTER_CLEARANCE)
groove_inner = s3d.cylinder("groove inner", FLANGE_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH + CUTTER_CLEARANCE)
s3d.cut(groove_outer, groove_inner)
groove_outer = s3d.at(groove_outer, z=FLANGE_THICKNESS + 2 - GROOVE_DEPTH)
s3d.cut(base, groove_outer)
s3d.hole(base, TAP_HOLE_DIAMETER, depth=TAP_HOLE_DEPTH, on=s3d.grid(TAP_COLS, TAP_ROWS, TAP_SPACING, TAP_SPACING).move(z=FLANGE_THICKNESS + 2 + HUB_HEIGHT - TAP_HOLE_DEPTH))
rib_outer = s3d.cylinder("rib outer", 2 * RIB_OUTER_RADIUS, RIB_THICKNESS)
rib_inner = s3d.at(s3d.cylinder("rib inner", 2 * RIB_INNER_RADIUS, RIB_THICKNESS + CUTTER_CLEARANCE), z=-1)
s3d.cut(rib_outer, rib_inner)
rib_outer = s3d.at(rib_outer, z=0)
s3d.join(base, rib_outer)
