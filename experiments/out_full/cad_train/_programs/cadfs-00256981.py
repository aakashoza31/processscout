import sand3d as s3d
import math

WIDTH = 254.0
HEIGHT = 127.0
CUTOUT_RADIUS = 50.8
DEPTH = 25.4
DRAFT_ANGLE = 3.0

profile = s3d.poly([(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2 - CUTOUT_RADIUS, HEIGHT / 2), s3d.arc(center=(WIDTH / 2, HEIGHT / 2), r=CUTOUT_RADIUS, start=180, end=270), (WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2)])
plate = s3d.extrude("drafted_profile", profile, DEPTH, taper=DRAFT_ANGLE)
