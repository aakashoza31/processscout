import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_DEPTH = 40.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.5
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
HOLE_COUNT = 6
Z_SLOT_WIDTH = 8.0
Z_SLOT_DEPTH = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0

cutter_clearance = WALL_THICKNESS + CHAMFER_SIZE
cutter_height = HEIGHT + 2 * cutter_clearance
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_depth = OUTER_DEPTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - WALL_THICKNESS
rib_width = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_center_y = OUTER_DEPTH / 2 - WALL_THICKNESS / 2

model = s3d.box("model", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_width, inner_depth, inner_height + cutter_clearance), z=WALL_THICKNESS)
s3d.cut(model, cavity)
slot = s3d.at(s3d.box("slot", Z_SLOT_WIDTH, Z_SLOT_DEPTH, cutter_height), z=HEIGHT / 2 - cutter_height / 2)
s3d.cut(model, slot)
s3d.hole(model, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=cutter_height)
s3d.chamfer(model, CHAMFER_SIZE, angle=30)
rib = s3d.at(s3d.box("rib", rib_width, RIB_THICKNESS, RIB_HEIGHT), y=rib_center_y, z=HEIGHT)
s3d.join(model, rib)