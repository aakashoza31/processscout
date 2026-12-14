import sand3d as s3d

RADIUS = 12.7
FIRST_LENGTH = 26.29
BEND_X = 54.77
BEND_Z = -16.3
END_X = 91.19

path = [(0, 0, 29), (FIRST_LENGTH, 0, 29), (BEND_X, 0, BEND_Z + 29), (END_X, 0, 29)]
shape = s3d.sweep("Sweep", s3d.circle(2 * RADIUS), path)
s3d.transform(shape, x=-2.632, z=0.0284)