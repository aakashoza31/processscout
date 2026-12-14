import sand3d as s3d

GEAR_OUTER_RADIUS = 45.0
GEAR_INNER_RADIUS = 20.0
GEAR_THICKNESS = 15.0
NUM_TEETH = 20
CHAMFER_LEN = 1.0

hub = s3d.cylinder("Gear hub", 2 * GEAR_INNER_RADIUS, GEAR_THICKNESS)
tooth = s3d.extrude("Tooth", s3d.poly([(-2.0, -1.9), (24.8, -4.2), (24.8, 4.2), (-2.0, 1.9)], chamfer=CHAMFER_LEN), GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0), x=GEAR_INNER_RADIUS)
s3d.join(hub, teeth)