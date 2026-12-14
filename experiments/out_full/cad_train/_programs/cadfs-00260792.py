import sand3d as s3d

BLADE_LENGTH = 71.0
BLADE_HALF_WIDTH = 0.4
BLADE_COUNT = 10
UPPER_DEPTH = 45.0
LOWER_DEPTH = 45.0
HUB_RADIUS = 5.0
THROUGH_HOLE_RADIUS = 1.1
SHALLOW_RECESS_RADIUS = 3.0
SHALLOW_RECESS_DEPTH = 0.1
SMALL_RECESS_RADIUS = 2.5
SMALL_RECESS_DEPTH = 3.0
STAR_OUTER_RADIUS = 1.29
STAR_INNER_RADIUS = 0.4

hub = s3d.at(s3d.cylinder("Rotor hub", 2 * HUB_RADIUS, UPPER_DEPTH), z=LOWER_DEPTH)
blade = s3d.at(s3d.extrude("Blade", s3d.rect(BLADE_LENGTH, 2 * BLADE_HALF_WIDTH), UPPER_DEPTH), x=BLADE_LENGTH / 2, z=LOWER_DEPTH)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, blades)
star_profile = s3d.polygon(20, 2 * STAR_OUTER_RADIUS)
star = s3d.extrude("Lower star hub", star_profile, LOWER_DEPTH)
s3d.join(hub, star)
s3d.hole(hub, 2 * THROUGH_HOLE_RADIUS, depth=UPPER_DEPTH, on=s3d.Frame((0, 0, LOWER_DEPTH + UPPER_DEPTH), normal=(0, 0, 1)))
s3d.hole(hub, 2 * SHALLOW_RECESS_RADIUS, depth=SHALLOW_RECESS_DEPTH, on=s3d.Frame((0, 0, LOWER_DEPTH + 2 * UPPER_DEPTH), normal=(0, 0, 1)))
s3d.hole(hub, 2 * SMALL_RECESS_RADIUS, depth=SMALL_RECESS_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))