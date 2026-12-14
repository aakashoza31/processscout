import sand3d as s3d

HUB_DIAMETER = 30.0
HUB_HEIGHT = 15.0
GEAR_OUTER_DIAMETER = 80.0
GEAR_THICKNESS = 12.0
TOOTH_WIDTH = 12.0
TOOTH_HEIGHT = 8.0
TOOTH_DEPTH = 6.0
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_COUNT = 12
VENT_HOLE_OFFSET = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
CHAMFER_LENGTH = 1.0

origin_shift = HUB_HEIGHT - GEAR_THICKNESS
cutter_extra_depth = 2 * CHAMFER_LENGTH
cutter_depth = GEAR_THICKNESS + cutter_extra_depth
mount_cutter_depth = HUB_HEIGHT + cutter_extra_depth
body = s3d.at(s3d.cylinder("Gear body", GEAR_OUTER_DIAMETER, GEAR_THICKNESS), z=origin_shift)
hub = s3d.cylinder("Hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.join(body, hub)
tooth = s3d.at(s3d.box("Tooth", TOOTH_WIDTH, TOOTH_HEIGHT, TOOTH_DEPTH), x=GEAR_OUTER_DIAMETER / 2 + TOOTH_DEPTH / 2, z=GEAR_THICKNESS / 2 + origin_shift)
tooth2 = s3d.transform(s3d.copy(tooth), rz=180)
s3d.join(body, tooth, tooth2)
s3d.hole(body, VENT_HOLE_DIAMETER, depth=cutter_depth, on=s3d.ring(VENT_HOLE_COUNT, GEAR_OUTER_DIAMETER / 2 - VENT_HOLE_OFFSET).move(z=GEAR_THICKNESS + origin_shift))
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=mount_cutter_depth, on=s3d.ring(4, MOUNT_HOLE_SPACING / 2).move(z=GEAR_THICKNESS + origin_shift))
s3d.chamfer(body, CHAMFER_LENGTH, edges="bottom")