import sand3d as s3d

MAIN_RADIUS = 3.175
MAIN_LENGTH = 76.2
HOLE_RADIUS = 1.27
HOLE_OFFSET = 2.54

body = s3d.at(s3d.cylinder("MainBody", 2 * MAIN_RADIUS, MAIN_LENGTH), rx=90, y=MAIN_LENGTH / 2, z=MAIN_RADIUS)
hole_frames = [s3d.Frame((0, -MAIN_LENGTH / 2 + HOLE_OFFSET, MAIN_RADIUS), normal=(1, 0, 0)), s3d.Frame((0, MAIN_LENGTH / 2 - HOLE_OFFSET, MAIN_RADIUS), normal=(1, 0, 0))]
s3d.hole(body, 2 * HOLE_RADIUS, on=hole_frames)