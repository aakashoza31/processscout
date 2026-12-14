import sand3d as s3d
OUTER_DIAMETER = 80
BLOCK_LENGTH = 30
CENTRAL_D_WIDTH = 30
D_RADIUS = 12
WALL_THICKNESS = 5
INNER_FILLET_RADIUS = 2
PLATE_THICKNESS = 5
PLATE_WIDTH = 15
GROOVE_WIDTH = 6
GROOVE_DEPTH = 2
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 40

outer_radius = OUTER_DIAMETER / 2
bore_height = BLOCK_LENGTH + 2 * WALL_THICKNESS
body_y = -PLATE_THICKNESS
plate_center_y = outer_radius + PLATE_THICKNESS / 2 - PLATE_THICKNESS
base = s3d.at(s3d.cylinder("result", OUTER_DIAMETER, BLOCK_LENGTH), y=body_y)
bore = s3d.at(s3d.cylinder("bore", D_RADIUS * 2, bore_height), y=body_y, z=BLOCK_LENGTH / 2)
groove = s3d.at(s3d.cylinder("groove", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), y=body_y, z=(BLOCK_LENGTH - GROOVE_WIDTH) / 2)
s3d.cut(base, bore, groove)
plate = s3d.at(s3d.box("plate", PLATE_THICKNESS, PLATE_WIDTH, BLOCK_LENGTH), x=PLATE_THICKNESS / 2, y=plate_center_y)
