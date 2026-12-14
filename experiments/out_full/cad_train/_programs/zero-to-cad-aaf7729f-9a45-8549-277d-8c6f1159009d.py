import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_FILLET_RADIUS = 6.0
HOLE_RADIUS = 4.0
HOLE_ROWS = 3
HOLE_COLUMNS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
TSLOT_VERTICAL_WIDTH = 12.0
TSLOT_LEG_LENGTH = 30.0
TSLOT_HEAD_WIDTH = 30.0
TSLOT_HEAD_HEIGHT = 12.0
EDGE_CHAMFER = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
vertical_slot = s3d.extrude("vertical_slot", s3d.slot(TSLOT_LEG_LENGTH, TSLOT_VERTICAL_WIDTH), PLATE_THICKNESS + 2 * (EDGE_CHAMFER + 1.0))
vertical_slot = s3d.at(vertical_slot, z=-(EDGE_CHAMFER + 1.0))
head_slot = s3d.extrude("head_slot", s3d.slot(TSLOT_HEAD_WIDTH, TSLOT_HEAD_HEIGHT), PLATE_THICKNESS + 2 * (EDGE_CHAMFER + 1.0))
head_slot = s3d.at(head_slot, z=-(EDGE_CHAMFER + 1.0), rz=90, y=TSLOT_LEG_LENGTH / 2 + TSLOT_HEAD_HEIGHT / 2)
s3d.cut(plate, vertical_slot, head_slot)