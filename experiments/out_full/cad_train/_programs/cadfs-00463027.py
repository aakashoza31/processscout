import sand3d as s3d

TUBE_RADIUS = 1.27
BEND_RADIUS = 31.75
BEND_ANGLE = 45.0

path = s3d.arc(center=(0, 0), r=BEND_RADIUS, start=180, end=135)
tube = s3d.sweep("BentTube", s3d.circle(2 * TUBE_RADIUS), path)
