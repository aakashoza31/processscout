import sand3d as s3d

TAG_LENGTH = 80.0
TAG_WIDTH = 30.0
TAG_THICKNESS = 2.0
CORNER_RADIUS = 3.0
LOOP_WIDTH = 12.0
LOOP_HEIGHT = 15.0
LOOP_HOLE_DIA = 5.0
PENETRATION = 0.2
FILLET_RAD = 0.3

plate = s3d.extrude("Tag plate", s3d.rect(TAG_LENGTH, TAG_WIDTH, r=CORNER_RADIUS), TAG_THICKNESS)
plate = s3d.at(plate, x=-(TAG_LENGTH + LOOP_WIDTH - 2 * PENETRATION) / 2, z=1)
loop_center = TAG_LENGTH / 2 - PENETRATION + LOOP_WIDTH / 2 - (TAG_LENGTH + LOOP_WIDTH - 2 * PENETRATION) / 2
loop = s3d.box("Loop", LOOP_WIDTH, LOOP_HEIGHT, TAG_THICKNESS)
loop = s3d.at(loop, x=loop_center, z=0)
loop = s3d.hole(loop, LOOP_HOLE_DIA, on=s3d.Frame((loop_center, 0, 1), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(plate, loop)
s3d.soften(plate, FILLET_RAD, angle=30)