import sand3d as s3d

PLATE_WIDTH = 558.8
PLATE_HEIGHT = 1981.2
PLATE_THICKNESS = 19.05
POCKET_INSET = 82.55
POCKET_HEIGHT = 863.6
POCKET_GAP = 88.9
POCKET_DEPTH = 6.35
CLEARANCE = 0.01

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
pocket_width = PLATE_WIDTH - 2 * POCKET_INSET
upper_y = PLATE_HEIGHT / 2 - POCKET_INSET - POCKET_HEIGHT / 2
lower_y = upper_y - POCKET_HEIGHT - POCKET_GAP
pocket = s3d.box("Pocket tool", pocket_width, POCKET_HEIGHT, POCKET_DEPTH + CLEARANCE)
pocket = s3d.at(pocket, z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(plate, s3d.at(pocket, y=upper_y), s3d.at(s3d.copy(pocket), y=lower_y))