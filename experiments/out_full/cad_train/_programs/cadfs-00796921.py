import sand3d as s3d
PLATE_RADIUS = 20
WING_RADIUS = 12.5
WING_OFFSET = 20
PLATE_DEPTH = 9
PLATE_OFFSET = 25
WING_RECESS_RADIUS = 10.5
WING_RECESS_DEPTH = 5
ARM_WIDTH = 3
ARM_INNER_GAP = 3
ARM_HALF_LENGTH = 10
ARM_DEPTH = 30
ARM_OFFSET = 25
HOLE_RADIUS = 2.5
HOLE_DEPTH = 10

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_DEPTH)
wings = s3d.at(s3d.cylinder("wings", 2 * WING_RADIUS, PLATE_DEPTH), on=s3d.ring(2, WING_OFFSET, start=0, angle=180))
s3d.join(plate, wings)
s3d.pocket(plate, s3d.circle(2 * WING_RECESS_RADIUS), depth=WING_RECESS_DEPTH, on=s3d.ring(2, WING_OFFSET, start=0, angle=180).move(z=PLATE_DEPTH))
arm_x = ARM_INNER_GAP / 2 + ARM_WIDTH / 2
arms = s3d.at(s3d.box("arms", ARM_WIDTH, 2 * ARM_HALF_LENGTH, ARM_DEPTH), on=s3d.ring(2, arm_x, start=0, angle=180), z=PLATE_DEPTH)
s3d.join(plate, arms)
hole_frames = s3d.ring(2, arm_x, start=0, angle=180).move(z=PLATE_DEPTH + ARM_DEPTH - HOLE_DEPTH / 2).turn(ry=90)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=ARM_WIDTH + 2, on=hole_frames)