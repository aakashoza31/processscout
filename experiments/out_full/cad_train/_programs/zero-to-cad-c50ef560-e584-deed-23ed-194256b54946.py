import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 30.0
MOUNT_THICKNESS = 5.0
WALL_THICKNESS = 2.0
BELLOWS_HEIGHT = 30.0
NUM_CORRUGATIONS = 6
CHAMFER_DISTANCE = 1.0

r_outer = OUTER_DIAMETER / 2
r_inner = INNER_DIAMETER / 2
step = BELLOWS_HEIGHT / (NUM_CORRUGATIONS * 2)
plate = s3d.revolve("MountingPlate", [(r_inner, 0), (r_outer, 0), (r_outer, MOUNT_THICKNESS - CHAMFER_DISTANCE), (r_outer - CHAMFER_DISTANCE, MOUNT_THICKNESS), (r_inner, MOUNT_THICKNESS)])
outer_profile = [(r_inner, 0), (r_outer, step), (r_inner, 2*step), (r_outer, 3*step), (r_inner, 4*step), (r_outer, 5*step), (r_inner, 6*step), (r_outer, 7*step), (r_inner, 8*step), (r_outer, 9*step), (r_inner, 10*step), (r_outer, 11*step), (r_inner, BELLOWS_HEIGHT)]
inner_profile = [(radius - WALL_THICKNESS, height) for radius, height in reversed(outer_profile)]
bellows = s3d.revolve("Bellows", outer_profile + inner_profile)
s3d.at(bellows, z=MOUNT_THICKNESS)