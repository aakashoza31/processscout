import sand3d as s3d

ARM_HALF_WIDTH = 25.4
ARM_LENGTH = 419.1
BASE_THICKNESS = 50.8
POST_HEIGHT = 901.7
PEG_RADIUS = 31.75
PEG_DEPTH = 304.8

cross = s3d.poly([(-ARM_LENGTH, -ARM_HALF_WIDTH), (-ARM_HALF_WIDTH, -ARM_HALF_WIDTH), (-ARM_HALF_WIDTH, -ARM_LENGTH), (ARM_HALF_WIDTH, -ARM_LENGTH), (ARM_HALF_WIDTH, -ARM_HALF_WIDTH), (ARM_LENGTH, -ARM_HALF_WIDTH), (ARM_LENGTH, ARM_HALF_WIDTH), (ARM_HALF_WIDTH, ARM_HALF_WIDTH), (ARM_HALF_WIDTH, ARM_LENGTH), (-ARM_HALF_WIDTH, ARM_LENGTH), (-ARM_HALF_WIDTH, ARM_HALF_WIDTH), (-ARM_LENGTH, ARM_HALF_WIDTH)])
base = s3d.extrude("CrossBase", cross, BASE_THICKNESS)
post_profile = s3d.rect(2 * ARM_HALF_WIDTH, 2 * ARM_HALF_WIDTH)
posts = s3d.at(s3d.extrude("Uprights", post_profile, POST_HEIGHT), on=s3d.ring(4, ARM_LENGTH, start=0, angle=360))
posts = s3d.at(posts, z=BASE_THICKNESS)
s3d.join(base, posts)
peg = s3d.cylinder("CenterPeg", 2 * PEG_RADIUS, PEG_DEPTH)
peg = s3d.at(peg, z=-PEG_DEPTH)
s3d.join(base, peg)