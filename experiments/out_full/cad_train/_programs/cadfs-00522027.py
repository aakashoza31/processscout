import sand3d as s3d

SLAB_DEPTH = 9
EXTRUDE_OFFSET = 25
X0 = 0
X_RIGHT = 321
X_LEFT = -169
X_DIAGONAL = -149
Y0 = 0
Y_LOWER = 296
Y_STEP = 316
Y_TOP = 630

body = s3d.extrude("Body", s3d.poly([(-76, -315), (245, -315), (245, 315), (-245, 315), (-245, 1), (-225, -19), (-76, -19)]), SLAB_DEPTH)
upper = s3d.at(s3d.extrude("Upper opening tool", s3d.rect(180, 120), SLAB_DEPTH + 2), x=-277, y=51, z=-1)
lower = s3d.at(s3d.extrude("Lower opening tool", s3d.rect(160, 120), SLAB_DEPTH + 2), x=-287, y=-225, z=-1)
s3d.cut(body, upper, lower)