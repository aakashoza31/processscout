import sand3d as s3d

TEETH = 30
GEAR_WIDTH = 7.0
ROOT_RADIUS = 8.55
TOOTH_RADIUS = 9.55
FLANGE_RADIUS = 11.5
FLANGE_THICKNESS = 1.5
HUB_RADIUS = 7.5
HUB_HEIGHT = 6.0
BORE_RADIUS = 2.5
CROSS_HOLE_RADIUS = 1.75
CROSS_HOLE_HEIGHT = 8.0
FLANGE_CHAMFER_WIDTH = 1.5
EDGE_FILLET_RADIUS = 0.25

gear = s3d.gear("toothed_wheel", TEETH, TOOTH_RADIUS * 2 / TEETH, GEAR_WIDTH)
gear = s3d.at(gear, z=FLANGE_THICKNESS)
lower_flange = s3d.cylinder("lower_flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
upper_flange = s3d.at(s3d.cylinder("upper_flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=GEAR_WIDTH + FLANGE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT), z=GEAR_WIDTH + 2 * FLANGE_THICKNESS)
s3d.join(gear, lower_flange, upper_flange, hub)
s3d.hole(gear, BORE_RADIUS * 2)
cross_z = CROSS_HOLE_HEIGHT + GEAR_WIDTH / 2 + FLANGE_THICKNESS
s3d.hole(gear, CROSS_HOLE_RADIUS * 2, on=s3d.Frame((0, 0, cross_z), normal=(1, 0, 0)))
s3d.hole(gear, CROSS_HOLE_RADIUS * 2, on=s3d.Frame((0, 0, cross_z), normal=(0, 1, 0)))
s3d.soften(gear, EDGE_FILLET_RADIUS, angle=35)
