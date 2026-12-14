import sand3d as s3d
MAIN_OUTER_RADIUS = 12.0
BRANCH_OUTER_RADIUS = 10.0
TEE_HEIGHT = 40.0
BRANCH_LENGTH = 30.0
WALL_THICKNESS = 2.5
FILLET_RADIUS = 2.0
vertical = s3d.extrude("Tee", s3d.circle(MAIN_OUTER_RADIUS * 2), TEE_HEIGHT, both=True)
s3d.fillet(vertical, FILLET_RADIUS, edges="top bottom")
s3d.at(vertical, z=TEE_HEIGHT / 2)
branch = s3d.extrude("Branch", s3d.circle(BRANCH_OUTER_RADIUS * 2), BRANCH_LENGTH, both=True)
s3d.fillet(branch, FILLET_RADIUS, edges="top bottom")
s3d.at(branch, ry=90, z=TEE_HEIGHT)
s3d.join(vertical, branch)