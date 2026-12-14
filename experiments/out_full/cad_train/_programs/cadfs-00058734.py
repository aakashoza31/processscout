import sand3d as s3d

HALF_WIDTH = 40.48
HALF_DEPTH = 37.53
HEIGHT = 127
FILLET_RADIUS = 12.7

part = s3d.extrude("FilletedExtrusion", s3d.poly([(-HALF_DEPTH, 0), (HALF_DEPTH, 0), (HALF_DEPTH, HEIGHT), (-HALF_DEPTH + FILLET_RADIUS, HEIGHT), s3d.arc(center=(-HALF_DEPTH + FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180)]), 2 * HALF_WIDTH, on=s3d.Frame((0, -HALF_WIDTH, 0), normal=(1, 0, 0), up=(0, 0, 1)))