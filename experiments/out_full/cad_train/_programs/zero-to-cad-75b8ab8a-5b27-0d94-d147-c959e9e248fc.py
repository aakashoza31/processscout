import sand3d as s3d
HOPPER_HEIGHT = 80.0
HOPPER_OUTER_DIA = 60.0
HOPPER_WALL_THICKNESS = 4.0
BASE_THICKNESS = 8.0
LIP_OVERHANG = 3.0
LIP_HEIGHT = 5.0
CHANNEL_DIA = 30.0
DRAIN_HOLE_DIA = 6.0
DRAIN_HOLE_COUNT = 12
DRAIN_HOLE_CENTER_HEIGHT = BASE_THICKNESS + HOPPER_HEIGHT * 0.3
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0
outer_radius = HOPPER_OUTER_DIA / 2
inner_radius = outer_radius - HOPPER_WALL_THICKNESS
total_height = HOPPER_HEIGHT + BASE_THICKNESS
radial_hole_center = outer_radius - HOPPER_WALL_THICKNESS / 2
hopper = s3d.cylinder("Hopper", HOPPER_OUTER_DIA, total_height)
s3d.pocket(hopper, s3d.circle(inner_radius * 2), depth=HOPPER_HEIGHT, on=hopper.face("top"))
lip = s3d.at(s3d.tube("Lip", (outer_radius + LIP_OVERHANG) * 2, inner_radius * 2, LIP_HEIGHT), z=total_height)
s3d.join(hopper, lip)
s3d.hole(hopper, CHANNEL_DIA, depth=total_height)
s3d.hole(hopper, DRAIN_HOLE_DIA, on=s3d.ring(DRAIN_HOLE_COUNT, radial_hole_center))
s3d.chamfer(hopper, CHAMFER_SIZE, angle=30)
s3d.fillet(hopper, FILLET_RADIUS, edges="top")