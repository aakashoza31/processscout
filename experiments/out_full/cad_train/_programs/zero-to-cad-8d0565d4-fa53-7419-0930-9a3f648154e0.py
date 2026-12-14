import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
WEB_WIDTH = 20.0
WEB_THICKNESS = 2.0
CLEARANCE = 0.01
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
recess_width = (PLATE_LENGTH - WEB_WIDTH) / 2.0 + CLEARANCE
recess_depth = PLATE_THICKNESS - WEB_THICKNESS + CLEARANCE
recess = s3d.box("Side recess tool", recess_width, PLATE_WIDTH + 2.0 * CLEARANCE, recess_depth)
recess_x = PLATE_LENGTH / 2.0 - recess_width / 2.0 + CLEARANCE / 2.0
recess_z = WEB_THICKNESS + (PLATE_THICKNESS - WEB_THICKNESS) / 2.0 + CLEARANCE / 2.0
recess = s3d.at(recess, x=recess_x, z=recess_z - recess_depth / 2.0)
other_recess = s3d.transform(s3d.copy(recess), mirror="x")
s3d.cut(plate, recess, other_recess)