import sand3d as s3d

OUTER_LOBE_RADIUS = 47.0
ROOT_RADIUS = 21.0
PLATE_THICKNESS = 3.0
ARM_COUNT = 4
ARM_HALF_WIDTH = 7.0
POST_CENTER_RADIUS = 40.0
POST_RADIUS = 4.975
POST_HEIGHT = 9.0
POST_CHAMFER = 1.0
GEAR_ROOT_RADIUS = 18.5
GEAR_TIP_RADIUS = 21.0
GEAR_TEETH = 40
GEAR_HEIGHT = 9.0
CENTRAL_HOLE_RADIUS = 9.05
CENTRAL_BOSS_RADIUS = 14.0

plate = s3d.extrude("four arm plate", s3d.rect(OUTER_LOBE_RADIUS * 2, ARM_HALF_WIDTH * 2), PLATE_THICKNESS)
plate = s3d.at(plate, z=GEAR_HEIGHT)
arm = s3d.at(s3d.extrude("arm", s3d.rect(OUTER_LOBE_RADIUS * 2, ARM_HALF_WIDTH * 2), PLATE_THICKNESS), rz=90, z=GEAR_HEIGHT)
s3d.join(plate, arm)
central = s3d.at(s3d.cylinder("central reinforcement", CENTRAL_BOSS_RADIUS * 2, PLATE_THICKNESS), z=GEAR_HEIGHT)
posts = s3d.at(s3d.cylinder("mounting boss", POST_RADIUS * 2, POST_HEIGHT), on=s3d.ring(ARM_COUNT, POST_CENTER_RADIUS), z=GEAR_HEIGHT + PLATE_THICKNESS)
gear = s3d.gear("lower toothed annulus", GEAR_TEETH, 0.9875, GEAR_HEIGHT, bore=CENTRAL_HOLE_RADIUS * 2)
s3d.join(plate, central, posts, gear)
s3d.hole(plate, CENTRAL_HOLE_RADIUS * 2, depth=PLATE_THICKNESS + GEAR_HEIGHT + POST_HEIGHT + 25.0, on=(0, 0))