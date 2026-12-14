import sand3d as s3d

WEB_THICKNESS = 10.0
FLANGE_WIDTH = 80.0
FLANGE_THICKNESS = 15.0
EXTRUDE_DEPTH = 30.0
CENTRAL_HOLE_DIAMETER = 12.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
SLOT_SPACING = 25.0
SLOT_ROWS = 2
CHAMFER_SIZE = 1.0

support = s3d.extrude("Support", s3d.poly([(-WEB_THICKNESS / 2, -FLANGE_THICKNESS), (-WEB_THICKNESS / 2, 0), (FLANGE_WIDTH / 2, 0), (FLANGE_WIDTH / 2, -FLANGE_THICKNESS)]), EXTRUDE_DEPTH)
s3d.hole(support, CENTRAL_HOLE_DIAMETER)
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), EXTRUDE_DEPTH + 2 * CHAMFER_SIZE)
support = s3d.cut(support, s3d.at(slots, on=s3d.grid(SLOT_ROWS, 1, SLOT_SPACING), z=-CHAMFER_SIZE))
s3d.chamfer(support, CHAMFER_SIZE, edges="bottom")