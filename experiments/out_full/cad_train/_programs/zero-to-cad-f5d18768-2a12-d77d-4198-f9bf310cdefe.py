import sand3d as s3d
TUBE_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 8.0
CLEARANCE = 0.2
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 45.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 12.0
TAB_THICKNESS = 6.0
TAB_HEIGHT = 4.0
outer_radius = OUTER_DIAMETER / 2
tube = s3d.cylinder("Tube", OUTER_DIAMETER, TUBE_LENGTH)
cavity = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
tube = s3d.cut(tube, cavity)
slot = s3d.at(s3d.box("Slot cutter", WALL_THICKNESS + CLEARANCE, TUBE_LENGTH + 2, SLOT_WIDTH), x=outer_radius - WALL_THICKNESS/2 - (WALL_THICKNESS + CLEARANCE)/2, z=TUBE_LENGTH/2 - SLOT_WIDTH/2)
tube = s3d.cut(tube, slot)
s3d.hole(tube, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[(outer_radius/2,0,TUBE_LENGTH),(-outer_radius/2,0,TUBE_LENGTH)])
s3d.chamfer(tube, CHAMFER_SIZE, angle=30)
tab = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), z=TUBE_LENGTH)
s3d.join(tube, tab)