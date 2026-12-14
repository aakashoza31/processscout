import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
BORE_DIAMETER = 12.0
SHOULDER_EXTENSION = 30.0
SHOULDER_HEIGHT = 15.0
MOUNT_CHAMFER_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
CLEARANCE = 2.0
SMALL_FILLET = 0.5

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
shoulder_radius = BORE_DIAMETER / 2 + CLEARANCE
shoulder_x = BLOCK_LENGTH / 2 - SHOULDER_EXTENSION / 2
shoulder_z = BLOCK_HEIGHT / 2 - SHOULDER_HEIGHT / 2
shoulder = s3d.at(s3d.cylinder("Shoulder", shoulder_radius * 2, SHOULDER_HEIGHT), x=shoulder_x, z=shoulder_z)
s3d.join(base, shoulder)
cutter_depth = BLOCK_HEIGHT + SHOULDER_HEIGHT + 2 * CLEARANCE
s3d.hole(base, BORE_DIAMETER, depth=cutter_depth)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), depth=cutter_depth)
ribs = s3d.at(s3d.box("Ribs", BLOCK_LENGTH - 2 * CLEARANCE, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
s3d.fillet(base, SMALL_FILLET, edges="side")